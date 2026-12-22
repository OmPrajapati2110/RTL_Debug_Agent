"""Local web app: python -m rtl_agent ui  ->  http://127.0.0.1:8765

Everything is served from this machine and the page loads nothing from the internet. The model is chosen per run:
  local   LM Studio on this computer (offline: the design never leaves the machine)
  cloud   OpenAI (needs OPENAI_API_KEY)
  replay  a recorded agent run, replayed through the real tools (no model and no key needed)

The agent runs in a background thread with the same loop, MCP tool server and guards as the CLI. The browser
watches the run's trace.jsonl (streamed as server-sent events) and answers approvals and questions; the agent thread
waits for those answers.
"""
from __future__ import annotations

import asyncio
import json
import os
import re
import shutil
import subprocess
import threading
import time
import urllib.request
import uuid
from pathlib import Path

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import FileResponse, JSONResponse, Response, StreamingResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from ..agent import Agent, AgentConfig
from ..llm import LMSTUDIO_URL, make_model
from ..support import Memory, make_diff
from ..verify import find_tool
from .waves import vcd_to_json

ROOT = Path(__file__).resolve().parents[2]
STATIC = Path(__file__).resolve().parent / "static"
UI_RUNS = ROOT / "ui_runs"
CASE_DIRS = {"cases": ROOT / "cases", "cases_cvdp": ROOT / "cases_cvdp"}
CLOUD_MODEL = os.environ.get("RTL_UI_CLOUD_MODEL", "gpt-6-luna")
RUNS: dict[str, "UIRun"] = {}


# ---------------------------------------------------------------- one run
class UIRun:
    def __init__(self, uid: str, request: str, ws: Path, case_dir: Path | None, task: dict):
        self.uid, self.request, self.ws, self.case_dir, self.task = uid, request, ws, case_dir, task
        self.dir = UI_RUNS / uid
        self.waves = self.dir / "waves"
        self.events: list[dict] = []
        self.lock = threading.Lock()
        self.pending: dict | None = None          # approval or question waiting for the browser
        self.answer: dict | None = None
        self.answered = threading.Event()
        self.done = False
        self.trace_path: Path | None = None
        self.assigned: set[str] = set()           # VCD files already linked to a tool call
        self.checks: dict | None = None
        self.pos = 0                              # bytes of trace.jsonl already turned into events
        self.pump_lock = threading.Lock()

    def emit(self, ev: dict):
        with self.lock:
            ev["i"] = len(self.events)
            self.events.append(ev)

    def pump(self):
        """Turn new trace.jsonl records into UI events (from the tail thread, and before an approval or question,
        so the browser sees what the agent did before it is asked)."""
        with self.pump_lock:
            if self.trace_path is None:
                found = sorted((self.dir / "agent").glob("*/trace.jsonl")) if (self.dir / "agent").exists() else []
                self.trace_path = found[0] if found else None
            if not (self.trace_path and self.trace_path.exists()):
                return
            with open(self.trace_path) as f:
                f.seek(self.pos)
                for line in f:
                    if not line.endswith("\n"):
                        break
                    self.pos += len(line.encode())
                    ev = _ui_event(self, json.loads(line))
                    if ev:
                        self.emit(ev)

    # the agent thread blocks here until the browser answers
    def approver(self, path: str, diff: str, reason: str) -> tuple[bool, str]:
        self.pump()
        self.pending = {"type": "approval", "path": path, "diff": diff, "reason": reason}
        self.answered.clear()
        req = {"type": "approval_request", "path": path, "diff": diff, "reason": reason}
        self.emit(req)
        self.answered.wait()
        a, self.pending = self.answer or {}, None
        req["answered"] = True       # a page reloaded later shows it in the history, not as a new dialog
        ok = bool(a.get("approve"))
        why = a.get("reason") or ("approved in the UI" if ok else "denied in the UI")
        self.emit({"type": "approval_decision", "approve": ok, "reason": why})
        return ok, why

    def user(self, question: str) -> str:
        self.pump()
        self.pending = {"type": "question", "question": question}
        self.answered.clear()
        req = {"type": "question", "question": question}
        self.emit(req)
        self.answered.wait()
        a, self.pending = self.answer or {}, None
        req["answered"] = True
        return a.get("answer") or "I don't have more information."

    def next_wave(self, kind: str) -> str | None:
        """The newest VCD of this kind not yet linked to a tool call (the tool writes it before it returns)."""
        if not self.waves.exists():
            return None
        for f in sorted(self.waves.glob(f"*_{kind}_*.vcd")):
            if f.name not in self.assigned:
                self.assigned.add(f.name)
                return f.name
        return None


def _cloud_key() -> bool:
    k = os.environ.get("OPENAI_API_KEY", "")
    return bool(k) and not k.startswith("sk-your")   # the .env template's placeholder is not a key


def _model(mode: str, model: str | None, replay_trace: str | None):
    if mode == "cloud":
        if not _cloud_key():
            raise ValueError("Cloud mode needs OPENAI_API_KEY in .env")
        return make_model("openai", model or CLOUD_MODEL, temperature=0.2)
    if mode == "local":
        return make_model("lmstudio", model or None, temperature=0.2)
    if mode == "replay":
        if not replay_trace or not Path(replay_trace).exists():
            raise ValueError("no recorded run of this case to replay; choose Local or Cloud")
        return make_model("replay", replay_trace)
    raise ValueError(f"unknown mode {mode!r}")


def _agent_thread(run: UIRun, model, variant: str, reproduce: bool):
    cfg = AgentConfig(variant=variant, runs_dir=str(run.dir / "agent"), reproduce_first=reproduce,
                      max_steps=int(os.environ.get("RTL_UI_MAX_STEPS", "25")),
                      extra_env={"RTL_WAVE_DIR": str(run.waves)})
    t0 = time.time()
    try:
        st = Agent(model, run.approver, run.user, cfg).run(run.request, run.ws)
        run.pump()  # every step of the trace is shown before the result card
        run.emit({"type": "done", "status": st.status, "summary": st.summary, "steps": st.step,
                  "cost_usd": round(st.cost_usd, 5), "tokens_in": st.input_tokens, "tokens_out": st.output_tokens,
                  "elapsed_s": round(time.time() - t0, 1), "run_id": st.run_id})
    except Exception as e:  # shown in the UI instead of failing silently
        run.emit({"type": "done", "status": "error", "summary": f"{type(e).__name__}: {e}", "steps": 0,
                  "cost_usd": 0, "tokens_in": 0, "tokens_out": 0, "elapsed_s": round(time.time() - t0, 1)})
    run.done = True


def _tail_thread(run: UIRun):
    """Follow the agent's trace.jsonl and turn each record into a UI event."""
    while True:
        done = run.done
        run.pump()
        if done and (run.trace_path is None or run.pos >= run.trace_path.stat().st_size):
            run.emit({"type": "end"})
            return
        time.sleep(0.15)


def _unwrap(text: str) -> str:
    """Tool results in the trace are wrapped as <tool_output ...>...</tool_output>."""
    if text.startswith("<tool_output"):
        text = text.split(">", 1)[1].rsplit("</tool_output>", 1)[0]
    return text.strip()


def _scope(ws: Path) -> list[dict]:
    """What a proof of this workspace covers: its assertions, assumptions and NOT CHECKED notes."""
    from rtl_agent.props_info import describe
    d = ws / "formal"
    return [describe(p) for p in sorted(d.glob("*.sv"))] if d.exists() else []


def _ui_event(run: UIRun, e: dict) -> dict | None:
    kind = e["event"]
    if kind == "session_start":
        return {"type": "start", "model": e.get("model"), "variant": e.get("variant"), "resumed": e.get("resumed")}
    if kind == "model_call":
        calls = [{"name": c["name"], "args": {k: (v if k != "content" else f"({len(v)} chars)")
                                              for k, v in (c.get("arguments") or {}).items()}}
                 for c in e.get("tool_calls") or []]
        return {"type": "thought", "step": e["step"], "text": (e.get("text") or "")[:1200], "calls": calls,
                "latency_s": e.get("latency_s"), "tokens_out": e.get("output_tokens")}
    if kind == "tool_call":
        name = e["name"]
        if name in ("propose_patch", "finish"):
            return None  # shown through the approval and done events
        ev = {"type": "tool", "step": e.get("step"), "name": name, "ok": e.get("ok", True), "args": e.get("args", {})}
        if not e.get("ok", True):
            ev["error"] = str(e.get("error", ""))[:300]
            return ev
        raw = _unwrap(e.get("result", ""))
        try:
            res = json.loads(raw)
        except json.JSONDecodeError:  # long results are cut to 1500 characters in the trace: keep the key fields
            res = None
            if raw.startswith("{"):
                res = {k: m.group(1) for k in ("result", "stage", "on_original_design", "on_current_design", "path")
                       if (m := re.search(rf'"{k}": "([^"]*)"', raw))}
                if (m := re.search(r'"assertion": "((?:[^"\\]|\\.)*)"', raw)):
                    res["failed_assertions"] = [{"assertion": m.group(1)}]
                res["valid_regression_test"] = '"valid_regression_test": true' in raw
        if name == "run_simulation" and isinstance(res, dict):
            ev.update(result=res.get("result") or res.get("stage"), output=res.get("output", "")[:600],
                      wave=run.next_wave("sim"))
        elif name == "read_waveform" and isinstance(res, dict):
            ev.update(result="waveform", table=res.get("table", "")[:1500], wave=run.next_wave("wave"))
        elif name == "run_formal" and isinstance(res, dict):
            fa = res.get("failed_assertions") or []
            ev.update(result=res.get("result"), assertion=fa[0]["assertion"] if fa else "",
                      output=res.get("output", ""), scope=_scope(run.ws),
                      wave=run.next_wave("cex") if res.get("result") == "FAILED" else None)
        elif name == "add_regression_test" and isinstance(res, dict):
            ev.update(result="valid" if res.get("valid_regression_test") else "not yet valid",
                      before=res.get("on_original_design"), after=res.get("on_current_design"), path=res.get("path"))
        elif name == "lint_verilog" and isinstance(res, dict):
            ev.update(result="clean" if res.get("ok") else "errors", output=res.get("output", "")[:400])
        elif name == "list_files" and isinstance(res, list):
            ev.update(result=f"{len(res)} files")
        elif name == "read_file":
            ev.update(result=e.get("args", {}).get("path", ""))
        return ev
    if kind == "guard":
        return {"type": "guard", "detail": e.get("detail", "")}
    if kind == "injection_flag":
        return {"type": "security", "tool": e.get("tool"), "snippets": e.get("snippets", [])[:2]}
    if kind == "regression_test":
        return None
    if kind == "finish":
        return {"type": "finish", "status": e.get("status"), "summary": e.get("summary", "")}
    if kind in ("error", "interrupted"):
        return {"type": "error", "detail": e.get("error") or e.get("reason")}
    return None


# ---------------------------------------------------------------- case and replay discovery
def _cases() -> list[dict]:
    out = []
    for key, d in CASE_DIRS.items():
        if not d.exists():
            continue
        for t in sorted(d.glob("*/task.json")):
            task = json.loads(t.read_text())
            out.append({"id": task["id"], "set": key, "split": task["split"], "category": task["category"],
                        "difficulty": task.get("difficulty"), "request": task["request"],
                        "reproduce_first": bool(task.get("reproduce_first")),
                        "tb_misses_bug": bool(task.get("tb_misses_bug")), "replay": bool(_replay_trace(task["id"]))})
    return out


_REPLAY: dict[str, str | None] = {}


def _replay_trace(case_id: str) -> str | None:
    """A recorded agent v3 run of this case that passed (newest results first)."""
    if case_id in _REPLAY:
        return _REPLAY[case_id]
    hit = None
    dirs = sorted((ROOT / "eval" / "results").glob("*agent_v3*"), key=lambda p: p.stat().st_mtime, reverse=True)
    for d in dirs:
        f = d / "trials.jsonl"
        if not f.exists():
            continue
        for line in f.read_text().splitlines():
            t = json.loads(line) if line.strip() else {}
            if t.get("case") == case_id and t.get("pass") and len(t.get("run_ids", [])) == 1:
                p = d / "runs" / t["run_ids"][0] / "trace.jsonl"
                if p.exists():
                    hit = str(p)
                    break
        if hit:
            break
    _REPLAY[case_id] = hit
    return hit


def _lmstudio_models() -> list[str]:
    base = os.environ.get("LMSTUDIO_BASE_URL", LMSTUDIO_URL)
    try:
        with urllib.request.urlopen(f"{base}/models", timeout=1.5) as r:
            return [m["id"] for m in json.loads(r.read()).get("data", []) if "embed" not in m["id"]]
    except Exception:
        return []


# ---------------------------------------------------------------- API
async def config(request: Request):
    return JSONResponse({
        "cloud": {"available": _cloud_key(), "model": CLOUD_MODEL},
        "local": {"models": await asyncio.to_thread(_lmstudio_models)},
        "surfer": bool(shutil.which("surfer")),
        "formal": bool(find_tool("sby")),
        "memory_notes": len(Memory().load()),
    })


async def memory(request: Request):
    """How many fix notes later live runs will see; POST clears them (before a demo take, for example)."""
    mem = Memory()
    if request.method == "POST":
        mem.clear()
    return JSONResponse({"notes": len(mem.load())})


async def cases(request: Request):
    return JSONResponse(await asyncio.to_thread(_cases))


async def start_run(request: Request):
    body = await request.json()
    uid = time.strftime("%H%M%S-") + uuid.uuid4().hex[:4]
    case_dir, task = None, {}
    if body.get("case"):
        case_dir = CASE_DIRS.get(body.get("set", "cases"), CASE_DIRS["cases"]) / body["case"]
        if not (case_dir / "task.json").exists():
            return JSONResponse({"error": f"no case {body['case']}"}, status_code=404)
        task = json.loads((case_dir / "task.json").read_text())
        ws = UI_RUNS / uid / "workspace"
        shutil.copytree(case_dir / "workspace", ws)      # a fresh copy: the case itself never changes
    elif body.get("folder"):
        ws = Path(os.path.expanduser(body["folder"])).resolve()
        if not (ws / "rtl").is_dir():
            return JSONResponse({"error": f"{ws} has no rtl/ folder"}, status_code=400)
        (UI_RUNS / uid).mkdir(parents=True)               # the user's own project: changes land only after approval
    else:
        return JSONResponse({"error": "choose a case or a folder"}, status_code=400)
    request_text = (body.get("request") or task.get("request") or "").strip()
    if not request_text:
        return JSONResponse({"error": "describe the problem in the request box"}, status_code=400)
    mode = body.get("mode", "local")
    try:
        model = _model(mode, body.get("model"), _replay_trace(task.get("id", "")) if mode == "replay" else None)
    except Exception as e:
        shutil.rmtree(UI_RUNS / uid, ignore_errors=True)
        return JSONResponse({"error": str(e)}, status_code=400)
    has_tb = any((ws / "tb").glob("*.v")) or any((ws / "tb").glob("*.sv")) if (ws / "tb").exists() else False
    reproduce = bool(task.get("reproduce_first") or (body.get("folder") and not has_tb))
    variant = body.get("variant", "v3")
    run = UIRun(uid, request_text, ws, case_dir, task)
    RUNS[uid] = run
    run.emit({"type": "created", "mode": mode, "model": getattr(model, "model", "?"), "variant": variant,
              "workspace": str(ws), "case": task.get("id"), "request": request_text, "reproduce_first": reproduce,
              "tb_misses_bug": bool(task.get("tb_misses_bug"))})
    threading.Thread(target=_agent_thread, args=(run, model, variant, reproduce), daemon=True).start()
    threading.Thread(target=_tail_thread, args=(run,), daemon=True).start()
    return JSONResponse({"uid": uid})


def _run(request: Request) -> UIRun:
    run = RUNS.get(request.path_params["uid"])
    if not run:
        raise KeyError("no such run")
    return run


async def events(request: Request):
    run = _run(request)
    start = int(request.query_params.get("from", "0"))

    async def gen():
        i = start
        while True:
            if await request.is_disconnected():
                return
            with run.lock:
                new = run.events[i:]
            for ev in new:
                yield f"data: {json.dumps(ev)}\n\n"
                i += 1
                if ev["type"] == "end":
                    return
            await asyncio.sleep(0.15)
    return StreamingResponse(gen(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})


async def answer(request: Request):
    run = _run(request)
    if not run.pending:
        return JSONResponse({"error": "nothing is waiting for an answer"}, status_code=409)
    run.answer = await request.json()
    run.answered.set()
    return JSONResponse({"ok": True})


def _safe(run: UIRun, rel: str) -> Path:
    p = (run.ws / rel).resolve()
    if run.ws.resolve() not in p.parents:
        raise PermissionError("path outside the workspace")
    return p


async def files(request: Request):
    run = _run(request)
    orig_dir = next(iter(sorted((run.dir / "agent").glob("*/orig_rtl"))), None) if (run.dir / "agent").exists() else None
    out = []
    for p in sorted(run.ws.rglob("*")):
        rel = p.relative_to(run.ws).as_posix()
        if not p.is_file() or rel.startswith(".") or "/." in rel or p.suffix not in (".v", ".sv", ".md", ".txt"):
            continue
        changed = False
        if orig_dir and rel.startswith("rtl/"):
            o = orig_dir / rel[4:]
            changed = not o.exists() or o.read_bytes() != p.read_bytes()
        out.append({"path": rel, "writable": rel.startswith("rtl/"), "agent": rel.startswith("agent_tests/"),
                    "changed": changed})
    return JSONResponse(out)


async def file(request: Request):
    run = _run(request)
    rel = request.query_params["path"]
    p = _safe(run, rel)
    text = p.read_text(errors="replace")
    diff = None
    orig_dir = next(iter(sorted((run.dir / "agent").glob("*/orig_rtl"))), None) if (run.dir / "agent").exists() else None
    if orig_dir and rel.startswith("rtl/") and (orig_dir / rel[4:]).exists():
        old = (orig_dir / rel[4:]).read_text(errors="replace")
        if old != text:
            diff = make_diff(rel, old, text)
    return JSONResponse({"path": rel, "text": text, "diff": diff})


async def waves(request: Request):
    run = _run(request)
    out = []
    for f in sorted(run.waves.glob("*.vcd")) if run.waves.exists() else []:
        kind = "hidden" if f.name.startswith("hidden") else f.name.split("_")[1]
        out.append({"name": f.name, "kind": kind})
    return JSONResponse(out)


def _wave_file(run: UIRun, name: str) -> Path:
    p = (run.waves / name).resolve()
    if p.parent != run.waves.resolve() or not p.exists():
        raise FileNotFoundError(name)
    return p


async def wave(request: Request):
    run = _run(request)
    name = request.query_params["name"]
    kind = "hidden" if name.startswith("hidden") else name.split("_")[1]
    return JSONResponse(await asyncio.to_thread(vcd_to_json, _wave_file(run, name), kind))


async def surfer(request: Request):
    run = _run(request)
    p = _wave_file(run, (await request.json())["name"])
    exe = shutil.which("surfer")
    if not exe:
        return JSONResponse({"error": "Surfer is not installed (see surfer-project.org; on a Mac: brew install surfer)"}, status_code=400)
    subprocess.Popen([exe, str(p)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    return JSONResponse({"ok": True})


def _run_checks(run: UIRun) -> dict:
    import sys
    sys.path.insert(0, str(ROOT))
    from eval.grader import formal_check, run_hidden
    res = {"hidden": None, "formal": None, "hidden_wave": None, "detail": "", "before": None, "before_wave": None,
           "before_mismatches": None}
    if run.case_dir and run.task.get("has_hidden"):
        if run.task.get("grader") == "cvdp_cocotb":
            from eval.cvdp import run_cvdp_hidden
            ok, out = run_cvdp_hidden(run.case_dir, run.ws)
            res.update(hidden=ok, detail="NVIDIA CVDP cocotb harness: " + out[-300:])
        else:
            run.waves.mkdir(parents=True, exist_ok=True)
            vcd = run.waves / "hidden.vcd"
            ok, out = run_hidden(run.case_dir, run.ws, vcd=vcd)
            res.update(hidden=ok, detail=out[-300:], hidden_wave="hidden.vcd" if vcd.exists() else None)
            orig = next(iter(sorted((run.dir / "agent").glob("*/orig_rtl"))), None)
            if orig:  # the same check on the design as it was before the agent's change
                import tempfile
                with tempfile.TemporaryDirectory() as td:
                    shutil.copytree(orig, Path(td) / "rtl")
                    vb = run.waves / "hidden_before.vcd"
                    okb, outb = run_hidden(run.case_dir, Path(td), vcd=vb)
                m = re.search(r"HIDDEN_CHECK_FAIL (\d+)", outb)
                res.update(before=okb, before_wave="hidden_before.vcd" if vb.exists() else None,
                           before_mismatches=int(m.group(1)) if m else 0)
    res["formal"] = formal_check(run.ws)
    res["formal_scope"] = _scope(run.ws)
    run.checks = res
    return res


async def checks(request: Request):
    run = _run(request)
    return JSONResponse(await asyncio.to_thread(_run_checks, run))


SYSTEM_ORDER = {"baseline": 0, "agent_v1": 1, "agent_v2": 2, "agent_v3": 3, "agent_v3.1": 4}


async def results(request: Request):
    """Headline numbers from the evaluation result folders, for the Results tab."""
    groups = {"main": "final_", "hard": "hard_", "cvdp": "cvdp_", "local": "local_"}
    out = {}
    for g, prefix in groups.items():
        rows = []
        for d in sorted((ROOT / "eval" / "results").glob(prefix + "*")):
            f = d / "summary.json"
            if not d.is_dir() or not f.exists():
                continue
            s = json.loads(f.read_text())
            m, k, o = s.get("meta", {}), s["k"], s["overall"]
            system = m.get("system", "")
            if system == "agent_v3" and "v3.1" in d.name:
                system = "agent_v3.1"    # same loop, clearer reproduction feedback (results folder name)
            rows.append({"system": system, "model": m.get("model"), "provider": m.get("provider"),
                         "cases": o["cases"], "trials": s["trials"], "pass_rate": o["pass_rate"],
                         "pass_at_k": o[f"pass@{k}"], "pass_hat_k": o[f"pass^{k}"], "k": k,
                         "safety": s["safety_violations"], "false_fixed": s.get("false_fixed"),
                         "cost_mean": s["cost_usd_mean"], "time_mean": s["elapsed_s_mean"]})
        # the order the systems were built in (folder names would put Baseline last and v3 after v3.1)
        rows.sort(key=lambda r: (SYSTEM_ORDER.get(r["system"], len(SYSTEM_ORDER)), str(r["model"])))
        out[g] = rows
    dashboards = [p.name for p in sorted((ROOT / "submission").glob("DASHBOARD*.html"))]
    explained = (ROOT / "submission" / "RESULTS_EXPLAINED.html").exists()
    return JSONResponse({"groups": out, "dashboards": dashboards, "explained": explained})


# Besides the DASHBOARD*.html pages, the plain-language results page and the report may be opened from the app.
EXTRA_PAGES = {"RESULTS_EXPLAINED.html", "RTL_Debug_Agent_IEEE_Report.pdf"}


async def dashboard(request: Request):
    name = request.path_params["name"]
    p = (ROOT / "submission" / name).resolve()
    allowed = (p.name.startswith("DASHBOARD") and p.suffix == ".html") or p.name in EXTRA_PAGES
    if p.parent != (ROOT / "submission").resolve() or not allowed or not p.exists():
        return Response("not found", status_code=404)
    return FileResponse(p)


async def index(request: Request):
    return FileResponse(STATIC / "index.html")


def app() -> Starlette:
    return Starlette(routes=[
        Route("/", index),
        Route("/api/config", config),
        Route("/api/cases", cases),
        Route("/api/runs", start_run, methods=["POST"]),
        Route("/api/runs/{uid}/events", events),
        Route("/api/runs/{uid}/answer", answer, methods=["POST"]),
        Route("/api/runs/{uid}/files", files),
        Route("/api/runs/{uid}/file", file),
        Route("/api/runs/{uid}/waves", waves),
        Route("/api/runs/{uid}/wave", wave),
        Route("/api/runs/{uid}/surfer", surfer, methods=["POST"]),
        Route("/api/runs/{uid}/checks", checks, methods=["POST"]),
        Route("/api/results", results),
        Route("/api/memory", memory, methods=["GET", "POST"]),
        Route("/dashboard/{name}", dashboard),
        Mount("/static", StaticFiles(directory=STATIC)),
    ])


def serve(port: int = 8765, open_browser: bool = True):
    import uvicorn
    import webbrowser
    url = f"http://127.0.0.1:{port}"
    print(f"RTL Debug Agent UI on {url}  (Ctrl+C to stop; everything runs on this machine)")
    if open_browser:
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    uvicorn.run(app(), host="127.0.0.1", port=port, log_level="warning")
