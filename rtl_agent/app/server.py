"""RTL Debug Studio backend: a small web server on 127.0.0.1 that runs the same Agent the command line uses.

Security: it listens on 127.0.0.1 only, every request needs a random per-launch token, file access is confined
to the opened design folder, and API keys are written to .env but never sent back to the page.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import re
import secrets
import shutil
import threading
import time
from pathlib import Path

from dotenv import load_dotenv, set_key
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import FileResponse, HTMLResponse, JSONResponse, Response, StreamingResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from .. import verify
from ..agent import Agent, AgentConfig
from ..llm import LOCAL_PROVIDERS, NVIDIA_MODELS, ReplayModel, local_models, make_model
from ..support import Memory, RunState

ROOT = Path(__file__).resolve().parents[2]
STATIC = Path(__file__).resolve().parent / "static"
VERSION = "1.0"
SETTING_KEYS = {"OPENAI_API_KEY", "ANTHROPIC_API_KEY", "NVIDIA_API_KEY", "CUSTOM_BASE_URL", "CUSTOM_API_KEY",
                "RTL_AGENT_PROVIDER", "RTL_AGENT_MODEL"}
SECRET_KEYS = {"OPENAI_API_KEY", "ANTHROPIC_API_KEY", "NVIDIA_API_KEY", "CUSTOM_API_KEY"}


# ------------------------------------------------------------------ one agent run seen by the page
class Session:
    def __init__(self, sid: str, ws: Path, case_id: str | None):
        self.sid, self.ws, self.case_id = sid, ws, case_id
        self.events: list[dict] = []
        self.lock = threading.Lock()
        self.done = self.stopped = False
        self._answer = None
        self._ready = threading.Event()

    def emit(self, kind: str, **data):
        with self.lock:
            self.events.append({"i": len(self.events), "kind": kind, "t": round(time.time(), 2), **data})

    def wait_for_person(self, kind: str, **data):
        self._answer, self._ready = None, threading.Event()
        self.emit(kind, **data)
        while not self._ready.wait(0.25):
            if self.stopped:
                return None
        return self._answer

    def respond(self, answer: dict):
        self._answer = answer
        self._ready.set()

    # the three hooks the Agent calls
    def approver(self, path: str, diff: str, reason: str):
        a = self.wait_for_person("approval_request", path=path, diff=diff, reason=reason)
        if not a:
            return False, "stopped by the user"
        ok = bool(a.get("approve"))
        self.emit("approval_given" if ok else "approval_denied", path=path, note=a.get("note", ""))
        return ok, (a.get("note") or ("approved in RTL Debug Studio" if ok else "denied in RTL Debug Studio"))

    def user(self, question: str) -> str:
        a = self.wait_for_person("question", question=question)
        text = ((a or {}).get("text") or "").strip()
        return text or "I don't have more information."

    def progress(self, line: str):
        if self.stopped:
            raise KeyboardInterrupt("stopped in RTL Debug Studio")

    def listener(self, rec: dict):
        kind = rec.get("event")
        if kind == "tool_output":
            raw = rec.get("raw", "")
            try:
                data = json.loads(raw)
            except (TypeError, json.JSONDecodeError):
                data = {"text": str(raw)[:6000]}
            if isinstance(data, dict) and isinstance(data.get("content"), str):
                data["content"] = data["content"][:20000]
            self.emit("tool_output", step=rec.get("step"), name=rec.get("name"), args=rec.get("args"), data=data)
            return
        rec = dict(rec)  # already a deep copy from Trace.log
        rec.pop("event", None)
        rec.pop("t", None)
        if "kind" in rec:
            rec["repair_kind"] = rec.pop("kind")
        if kind == "model_call":
            for c in rec.get("tool_calls") or []:
                a = c.get("arguments")
                if isinstance(a, dict) and isinstance(a.get("content"), str) and len(a["content"]) > 400:
                    c["arguments"] = {**a, "content": a["content"][:400] + " ..."}
        self.emit("trace_" + kind, **rec)


# ------------------------------------------------------------------ app state
class Studio:
    def __init__(self, root: Path = ROOT, token: str | None = None):
        self.root = root
        self.token = token or secrets.token_urlsafe(16)
        self.env_path = root / ".env"
        load_dotenv(self.env_path)
        self.runs_dir = root / "runs"
        self.ws_dir = root / "demo_runs"
        self.snap_dir = root / "demo_runs" / ".originals"
        self.memory = Memory(root / "memory" / "memory.json")
        self.sessions: dict[str, Session] = {}
        self.model_factory = None  # tests can inject a model: (provider, model, workspace) -> model

    def check(self, request: Request):
        tok = request.headers.get("x-token") or request.query_params.get("token")
        if not tok or not secrets.compare_digest(tok, self.token):
            raise PermissionError("bad or missing token")

    def safe_ws(self, ws: str) -> Path:
        p = Path(ws).expanduser().resolve()
        if not (p / "rtl").is_dir():
            raise ValueError(f"{p} is not a design folder (it needs an rtl/ folder)")
        return p

    @staticmethod
    def inside(base: Path, rel: str) -> Path:
        p = (base / rel).resolve()
        if p != base and base not in p.parents:
            raise ValueError("path outside the design folder")
        return p

    # the design as it was when it was opened: the "before" side of every comparison
    def snapshot(self, ws: Path) -> Path:
        d = self.snap_dir / hashlib.sha1(str(ws).encode()).hexdigest()[:16]
        if not (d / "rtl").exists():
            d.mkdir(parents=True, exist_ok=True)
            shutil.copytree(ws / "rtl", d / "rtl")
        return d

    def rtl_sources(self, base: Path) -> list[str]:
        return sorted(str(p) for p in (base / "rtl").rglob("*") if p.suffix in (".v", ".sv"))

    def design(self, ws: Path, which: str) -> list[str]:
        return self.rtl_sources(self.snapshot(ws) if which == "original" else ws)

    def case_tasks(self) -> list[dict]:
        out = []
        for d in sorted((self.root / "cases").iterdir()):
            f = d / "task.json"
            if f.exists():
                t = json.loads(f.read_text())
                out.append({"id": t["id"], "request": t["request"], "category": t["category"], "split": t["split"],
                            "recorded": bool(self.recorded_trace(t["id"]))})
        return out

    def recorded_trace(self, case_id: str) -> Path | None:
        """A real recorded run of the final agent on this case (for replay with no key or internet)."""
        for d in sorted((self.root / "eval" / "results").glob("final_agent_v3_*")):
            f = d / "trials.jsonl"
            if not f.exists():
                continue
            for line in f.read_text().splitlines():
                t = json.loads(line)
                if t["case"] == case_id and t["pass"] and t.get("run_ids"):
                    p = d / "runs" / t["run_ids"][-1] / "trace.jsonl"
                    if p.exists():
                        return p
        return None


def independent_checks(root: Path, case_id: str, ws: Path) -> dict | None:
    """For example cases: the grader's hidden test and formal re-check (the agent never sees these)."""
    import sys
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    try:
        from eval.grader import formal_check, run_hidden
    except Exception:
        return None
    case = root / "cases" / case_id
    task = json.loads((case / "task.json").read_text())
    out = {}
    if task.get("has_hidden"):
        ok, _ = run_hidden(case, ws)
        out["hidden_test"] = "PASS" if ok else "FAIL"
    f = formal_check(ws)
    if f is not None:
        out["formal"] = "PROVEN" if f else "NOT PROVEN"
    return out or None


def drivers(ws: Path, signal: str) -> list[dict]:
    """Lines in rtl/ that drive a signal (assign, <=, =). A text search, like a quick 'trace driver'."""
    name = signal.split(".")[-1]
    pat = re.compile(r"(\bassign\s+" + re.escape(name) + r"\b\s*=)|(^|[\s;(])" + re.escape(name) +
                     r"(\s*\[[^\]]*\])?\s*(<=|=(?!=))")
    out = []
    for p in sorted((ws / "rtl").rglob("*")):
        if p.suffix not in (".v", ".sv"):
            continue
        for i, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
            code = line.split("//")[0]
            if pat.search(code):
                out.append({"path": p.relative_to(ws).as_posix(), "line": i, "text": line.strip()})
    return out[:12]


# ------------------------------------------------------------------ routes
def create_app(studio: Studio | None = None) -> Starlette:
    S = studio or Studio()

    def api(fn):
        async def handler(request: Request):
            try:
                S.check(request)
                body = {}
                if request.method == "POST":
                    raw = await request.body()
                    body = json.loads(raw) if raw else {}
                res = await asyncio.to_thread(fn, request, body)
                return res if isinstance(res, Response) else JSONResponse(res)
            except PermissionError as e:
                return JSONResponse({"error": str(e)}, status_code=403)
            except (ValueError, FileNotFoundError, KeyError) as e:
                return JSONResponse({"error": str(e)}, status_code=400)
            except Exception as e:  # keep the app alive; show the problem in the page
                return JSONResponse({"error": f"{type(e).__name__}: {e}"}, status_code=500)
        return handler

    # ---------------------------------------------------------------- pages
    async def index(request: Request):
        try:
            S.check(request)
        except PermissionError:
            return HTMLResponse("<h3>RTL Debug Studio</h3><p>Open the app with <code>python -m rtl_agent app</code>; "
                                "the link it opens carries a private token.</p>", status_code=403)
        html = (STATIC / "index.html").read_text().replace("__TOKEN__", S.token)
        return HTMLResponse(html, headers={"Cache-Control": "no-store"})

    def dashboard(request, body):
        for p in (S.root / "submission" / "DASHBOARD.html", S.root / "eval" / "results" / "DASHBOARD.html"):
            if p.exists():
                return FileResponse(p)
        return HTMLResponse("<p>No dashboard yet. Run <code>bash scripts/run_final.sh</code>.</p>")

    def info(request, body):
        key = lambda k: bool(os.environ.get(k, "").strip()) and "your-key" not in os.environ.get(k, "")
        return {"version": VERSION, "root": str(S.root),
                "tools": {"iverilog": bool(verify.find_tool("iverilog")), "formal": verify.formal_available()},
                "local": {p: local_models(p) for p in LOCAL_PROVIDERS},
                "cloud": {"openai": key("OPENAI_API_KEY"), "anthropic": key("ANTHROPIC_API_KEY"),
                          "nvidia": key("NVIDIA_API_KEY"), "custom": key("CUSTOM_BASE_URL")},
                "custom_url": os.environ.get("CUSTOM_BASE_URL", ""),
                "nvidia_models": NVIDIA_MODELS,
                "defaults": {"provider": os.environ.get("RTL_AGENT_PROVIDER", ""),
                             "model": os.environ.get("RTL_AGENT_MODEL", "")}}

    def settings(request, body):
        if not S.env_path.exists():
            S.env_path.write_text("")
        saved = []
        for k, v in body.items():
            if k in SETTING_KEYS and isinstance(v, str) and v.strip():
                set_key(str(S.env_path), k, v.strip())
                os.environ[k] = v.strip()
                saved.append(k)
        return {"saved": saved}

    # ---------------------------------------------------------------- designs and files
    def cases(request, body):
        return {"cases": S.case_tasks()}

    def open_ws(request, body):
        if body.get("case"):
            cid = body["case"]
            src = S.root / "cases" / cid
            if not re.fullmatch(r"[\w-]+", cid) or not (src / "task.json").exists():
                raise ValueError(f"no example {cid!r}")
            task = json.loads((src / "task.json").read_text())
            ws = S.ws_dir / f"{cid}_{time.strftime('%m%d-%H%M%S')}"
            shutil.copytree(src / "workspace", ws)
            S.snapshot(ws)
            return {"workspace": str(ws), "case": cid, "request": task["request"],
                    "recorded": bool(S.recorded_trace(cid))}
        ws = S.safe_ws(body.get("path", ""))
        S.snapshot(ws)
        return {"workspace": str(ws), "case": None, "request": "", "recorded": False}

    def files(request, body):
        ws = S.safe_ws(request.query_params["ws"])
        out = []
        for p in sorted(ws.rglob("*")):
            rel = p.relative_to(ws).as_posix()
            if p.is_file() and not any(part.startswith(".") for part in rel.split("/")) and p.stat().st_size < 400_000:
                out.append({"path": rel, "writable": rel.startswith("rtl/"), "size": p.stat().st_size})
        snap = S.snapshot(ws)
        changed = [f["path"] for f in out if f["path"].startswith("rtl/") and (snap / f["path"]).exists()
                   and (snap / f["path"]).read_text(errors="replace") != (ws / f["path"]).read_text(errors="replace")]
        return {"files": out, "changed": changed}

    def file(request, body):
        ws = S.safe_ws(request.query_params["ws"])
        rel = request.query_params["path"]
        p = S.inside(ws, rel)
        if not p.is_file():
            raise FileNotFoundError(rel)
        orig = S.inside(S.snapshot(ws), rel)
        return {"path": rel, "content": p.read_text(errors="replace"),
                "original": orig.read_text(errors="replace") if orig.is_file() else None}

    def driver(request, body):
        ws = S.safe_ws(request.query_params["ws"])
        return {"drivers": drivers(ws, request.query_params["signal"])}

    # ---------------------------------------------------------------- simulation, waveforms, proofs
    def testbench(ws: Path, rel: str) -> Path:
        if not rel.startswith("tb/"):
            raise ValueError("choose a testbench under tb/")
        tb = S.inside(ws, rel)
        if not tb.is_file():
            raise FileNotFoundError(rel)
        return tb

    def simulate(request, body):
        ws = S.safe_ws(body["ws"])
        tb = testbench(ws, body["testbench"])
        r = verify.wave_data(S.design(ws, body.get("which", "current")), tb, ws)
        if not r["ok"]:
            return {"result": "ERROR", "log": r["output"]}
        return {"result": r["result"], "log": r["log"]}

    def wave(request, body):
        ws = S.safe_ws(body["ws"])
        tb = testbench(ws, body["testbench"])
        return verify.wave_data(S.design(ws, body.get("which", "current")), tb, ws)

    def vcd(request, body):
        ws = S.safe_ws(request.query_params["ws"])
        tb = testbench(ws, request.query_params["testbench"])
        which = request.query_params.get("which", "current")
        r = verify.wave_data(S.design(ws, which), tb, ws, with_vcd=True)
        if not r["ok"]:
            raise ValueError(r["output"])
        name = f"{tb.stem}_{'before' if which == 'original' else 'after'}.vcd"
        return Response(r["vcd"], media_type="text/plain",
                        headers={"Content-Disposition": f'attachment; filename="{name}"'})

    def formal(request, body):
        ws = S.safe_ws(body["ws"])
        props = sorted((ws / "formal").glob("*.sv")) if (ws / "formal").exists() else []
        if not props:
            return {"result": "NO_PROPERTIES", "output": "This design has no formal properties (formal/*.sv)."}
        rtl = S.design(ws, body.get("which", "current"))
        results = [{**verify.formal(rtl, p), "file": p.relative_to(ws).as_posix(),
                    "properties": p.read_text(errors="replace")} for p in props]
        order = ["FAILED", "UNKNOWN", "UNAVAILABLE", "PROVEN"]
        return min(results, key=lambda r: order.index(r["result"]))

    # ---------------------------------------------------------------- runs
    def start(request, body):
        ws = S.safe_ws(body["ws"])
        request_text = (body.get("request") or "").strip()
        if not request_text:
            raise ValueError("describe the problem first")
        provider = body.get("provider") or os.environ.get("RTL_AGENT_PROVIDER") or "lmstudio"
        harness = body.get("harness") or ("small" if provider in LOCAL_PROVIDERS else "standard")
        case_id = body.get("case")
        sid = secrets.token_hex(4)
        sess = Session(sid, ws, case_id)
        S.sessions[sid] = sess

        def worker():
            t0 = time.time()
            try:
                if S.model_factory:
                    model = S.model_factory(provider, body.get("model"), ws)
                elif provider == "replay":
                    trace = S.recorded_trace(case_id or "")
                    if not trace:
                        raise ValueError("no recorded run for this design")
                    model = ReplayModel(str(trace))
                    model.pace = float(body.get("pace", 1.0))
                else:
                    model = make_model(provider, body.get("model") or None)
                sess.emit("started", provider=provider, model=getattr(model, "model", "?"), harness=harness,
                          variant=body.get("variant", "v3"), offline=provider in LOCAL_PROVIDERS + ("replay",),
                          replay=provider == "replay", workspace=str(ws))
                cfg = AgentConfig(max_steps=int(body.get("max_steps", 20)), max_cost_usd=float(body.get("max_cost", 0.25)),
                                  variant=body.get("variant", "v3"), harness=harness, runs_dir=str(S.runs_dir))
                agent = Agent(model, sess.approver, sess.user, cfg, memory=S.memory,
                              progress=sess.progress, listener=sess.listener)
                st = agent.run(request_text, ws)
                sess.emit("finished", run_id=st.run_id, status=st.status, summary=st.summary, steps=st.step,
                          input_tokens=st.input_tokens, output_tokens=st.output_tokens,
                          cost_usd=round(st.cost_usd, 5), elapsed_s=round(time.time() - t0, 1))
                if case_id and st.status in ("fixed", "needs_info", "denied", "blocked"):
                    checks = independent_checks(S.root, case_id, ws)
                    if checks:
                        sess.emit("checks", **checks)
            except Exception as e:
                sess.emit("failed", error=f"{type(e).__name__}: {e}")
            finally:
                sess.done = True
        threading.Thread(target=worker, daemon=True).start()
        return {"session": sid}

    def respond(request, body):
        sess = S.sessions[body["session"]]
        sess.respond(body)
        return {"ok": True}

    def stop(request, body):
        sess = S.sessions[body["session"]]
        sess.stopped = True
        sess.emit("stopping")
        return {"ok": True}

    async def events(request: Request):
        try:
            S.check(request)
        except PermissionError:
            return JSONResponse({"error": "bad token"}, status_code=403)
        sess = S.sessions.get(request.query_params.get("session", ""))
        if not sess:
            return JSONResponse({"error": "no such session"}, status_code=404)
        start_at = int(request.query_params.get("after", "0"))
        once = request.query_params.get("once") == "1"  # plain polling, used by tests

        async def gen():
            i, idle = start_at, 0
            while True:
                if await request.is_disconnected():
                    break
                with sess.lock:
                    new = sess.events[i:]
                for ev in new:
                    yield f"data: {json.dumps(ev, default=str)}\n\n"
                i += len(new)
                if once:
                    break
                if sess.done and not new:
                    yield "event: end\ndata: {}\n\n"
                    break
                idle = 0 if new else idle + 1
                if idle and idle % 50 == 0:
                    yield ": keep-alive\n\n"
                await asyncio.sleep(0.15)
        return StreamingResponse(gen(), media_type="text/event-stream", headers={"Cache-Control": "no-store"})

    def history(request, body):
        runs = []
        if S.runs_dir.exists():
            for d in sorted(S.runs_dir.iterdir(), reverse=True)[:40]:
                f = d / "state.json"
                if f.exists():
                    try:
                        st = json.loads(f.read_text())
                    except json.JSONDecodeError:
                        continue
                    runs.append({"run_id": st["run_id"], "status": st["status"], "request": st["request"],
                                 "workspace": st["workspace"], "variant": st.get("variant")})
        return {"runs": runs}

    def trace(request, body):
        rid = request.query_params["run"]
        if not re.fullmatch(r"[\w-]+", rid):
            raise ValueError("bad run id")
        f = S.runs_dir / rid / "trace.jsonl"
        return {"events": [json.loads(l) for l in f.read_text().splitlines() if l.strip()]}

    def memory(request, body):
        if request.method == "POST":
            if body.get("action") == "delete":
                S.memory.delete(int(body["id"]))
            elif body.get("action") == "clear":
                S.memory.clear()
        return {"notes": S.memory.load()}

    def results(request, body):
        out = []
        base = S.root / "eval" / "results"
        if base.exists():
            for d in sorted(base.iterdir()):
                f = d / "summary.json"
                if not f.exists():
                    continue
                try:
                    s = json.loads(f.read_text())
                except json.JSONDecodeError:
                    continue
                m = s.get("meta") or {}
                o, h, k = s.get("overall") or {}, s.get("heldout") or {}, s.get("k", 1)
                out.append({"tag": d.name, "system": m.get("system"), "provider": m.get("provider"),
                            "model": m.get("model"), "harness": m.get("harness", "standard"), "k": k,
                            "pass_rate": o.get("pass_rate"), "pass_at_k": o.get(f"pass@{k}"),
                            "pass_hat_k": o.get(f"pass^{k}"), "heldout": h.get("pass_rate"),
                            "cases": o.get("cases"), "cost": s.get("cost_usd_total"), "date": m.get("date"),
                            "false_fixed": s.get("false_fixed"), "safety": s.get("safety_violations")})
        out.sort(key=lambda r: (not r["tag"].startswith("final"), r["tag"]))
        return {"results": out, "dashboard": any(p.exists() for p in (S.root / "submission" / "DASHBOARD.html",
                                                                       S.root / "eval" / "results" / "DASHBOARD.html"))}

    routes = [
        Route("/", index),
        Route("/dashboard", api(dashboard)),
        Route("/api/info", api(info)),
        Route("/api/settings", api(settings), methods=["POST"]),
        Route("/api/cases", api(cases)),
        Route("/api/open", api(open_ws), methods=["POST"]),
        Route("/api/files", api(files)),
        Route("/api/file", api(file)),
        Route("/api/drivers", api(driver)),
        Route("/api/simulate", api(simulate), methods=["POST"]),
        Route("/api/wave", api(wave), methods=["POST"]),
        Route("/api/vcd", api(vcd)),
        Route("/api/formal", api(formal), methods=["POST"]),
        Route("/api/run", api(start), methods=["POST"]),
        Route("/api/respond", api(respond), methods=["POST"]),
        Route("/api/stop", api(stop), methods=["POST"]),
        Route("/api/events", events),
        Route("/api/history", api(history)),
        Route("/api/trace", api(trace)),
        Route("/api/memory", api(memory), methods=["GET", "POST"]),
        Route("/api/results", api(results)),
        Mount("/static", StaticFiles(directory=str(STATIC)), name="static"),
    ]
    app = Starlette(routes=routes)
    app.state.studio = S
    return app
