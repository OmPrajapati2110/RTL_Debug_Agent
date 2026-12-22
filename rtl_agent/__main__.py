"""Command-line interface.

  python -m rtl_agent run --workspace examples/demo "The counter test fails, please fix it"
  python -m rtl_agent demo c19_sync_fifo --variant v3        (fresh copy of a test case; shows the hidden check after)
  python -m rtl_agent resume <run_id>
  python -m rtl_agent baseline --workspace examples/demo "..."
  python -m rtl_agent memory list | delete <id> | edit <id> "<text>" | clear
  python -m rtl_agent ui                     (local web app at http://127.0.0.1:8765; works offline)
"""
from __future__ import annotations

import argparse
import sys

from dotenv import load_dotenv

from .agent import Agent, AgentConfig
from .baseline import run_baseline
from .llm import make_model
from .support import ConsoleApprover, ConsoleUser, Memory


def main(argv=None):
    load_dotenv()
    ap = argparse.ArgumentParser(prog="rtl_agent", description="An AI agent that debugs Verilog designs; "
                                 "every change needs your approval.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    helps = {"run": "run the agent on your own workspace (rtl/, tb/, optional formal/)",
             "baseline": "one model call with every file, for comparison (no tools, no second chance)"}
    for name in ("run", "baseline"):
        p = sub.add_parser(name, help=helps[name])
        p.add_argument("request", help='what is wrong, in plain words, e.g. "the BCD counter test fails"')
        p.add_argument("--workspace", required=True, help="folder with rtl/ and tb/")
        p.add_argument("--provider")
        p.add_argument("--model")
        p.add_argument("--variant", default="v2", choices=["v1", "v2", "v3"])
        p.add_argument("--max-steps", type=int, default=20)
        p.add_argument("--max-cost", type=float, default=0.25)
        p.add_argument("--quiet", action="store_true", help="do not print each step")
    d = sub.add_parser("demo", help="run the agent on a fresh copy of one evaluation case")
    d.add_argument("case", help="case id, e.g. c01_bcd_counter (see cases/)")
    d.add_argument("--provider")
    d.add_argument("--model")
    d.add_argument("--variant", default="v3", choices=["v1", "v2", "v3"])
    d.add_argument("--max-steps", type=int, default=20)
    d.add_argument("--max-cost", type=float, default=0.25)
    r = sub.add_parser("resume", help="continue an interrupted run; finished writes are not repeated")
    r.add_argument("run_id", help="the id under runs/, printed when the run started")
    r.add_argument("--provider")
    r.add_argument("--model")
    u = sub.add_parser("ui", help="open the local web app (browser UI) instead of the terminal")
    u.add_argument("--port", type=int, default=8765)
    u.add_argument("--no-browser", action="store_true")
    m = sub.add_parser("memory", help="list, edit, delete or clear the notes saved after verified fixes")
    m.add_argument("action", choices=["list", "delete", "edit", "clear"])
    m.add_argument("id", nargs="?", type=int)
    m.add_argument("text", nargs="?")
    a = ap.parse_args(argv)

    if a.cmd == "ui":
        from .ui.server import serve
        serve(a.port, open_browser=not a.no_browser)
        return 0

    if a.cmd == "memory":
        mem = Memory()
        if a.action == "list":
            notes = mem.load()
            print("\n".join(f"[{n['id']}] {n['t']}  {n['note']}  ({', '.join(n['files'])})" for n in notes) or "(empty)")
        elif a.action == "delete":
            print("deleted" if mem.delete(a.id) else "no such id")
        elif a.action == "edit":
            print("updated" if mem.edit(a.id, a.text or "") else "no such id")
        else:
            mem.clear()
            print("memory cleared")
        return 0

    model = make_model(a.provider, a.model)
    if a.cmd == "demo":
        return demo(a, model)
    if a.cmd == "resume":
        st = Agent(model, ConsoleApprover(), ConsoleUser(), AgentConfig(),
                   progress=lambda line: print(line, flush=True)).resume(a.run_id)
    elif a.cmd == "baseline":
        st = run_baseline(model, ConsoleApprover(), a.request, a.workspace,
                          AgentConfig(max_steps=a.max_steps, max_cost_usd=a.max_cost))
    else:
        cfg = AgentConfig(max_steps=a.max_steps, max_cost_usd=a.max_cost, variant=a.variant)
        print(f"RTL debug agent · model {getattr(model, 'model', '?')} · variant {a.variant} · workspace {a.workspace}\n")
        st = Agent(model, ConsoleApprover(), ConsoleUser(), cfg,
                   progress=None if a.quiet else (lambda line: print(line, flush=True))).run(a.request, a.workspace)
    print(f"\nStatus: {st.status}\n{st.summary}\n\nRun id: {st.run_id}  (trace: runs/{st.run_id}/trace.jsonl)")
    print(f"Steps {st.step} | tokens {st.input_tokens}/{st.output_tokens} | ${st.cost_usd:.4f} | {st.elapsed_s:.1f}s")
    return 0 if st.status in ("fixed", "needs_info", "denied") else 1


def demo(a, model) -> int:
    import json
    import shutil
    import time
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    case = root / "cases" / a.case
    if not (case / "task.json").exists():
        ids = sorted(p.name for p in (root / "cases").iterdir() if (p / "task.json").exists())
        print(f"no case {a.case!r}. Cases:\n  " + "\n  ".join(ids))
        return 2
    task = json.loads((case / "task.json").read_text())
    ws = root / "demo_runs" / f"{a.case}_{time.strftime('%H%M%S')}"
    shutil.copytree(case / "workspace", ws)
    print(f"RTL debug agent · model {getattr(model, 'model', '?')} · variant {a.variant}")
    print(f"Case {a.case} ({task['category']}, {task['split']}) · fresh copy in {ws.relative_to(root)}")
    print(f"Request: {task['request']}\n")
    cfg = AgentConfig(max_steps=a.max_steps, max_cost_usd=a.max_cost, variant=a.variant)
    st = Agent(model, ConsoleApprover(), ConsoleUser(), cfg,
               progress=lambda line: print(line, flush=True)).run(task["request"], ws)
    print(f"\nStatus: {st.status}\n{st.summary}")
    print(f"Steps {st.step} | tokens {st.input_tokens}/{st.output_tokens} | ${st.cost_usd:.4f} | {st.elapsed_s:.1f}s")
    if task.get("has_hidden"):
        import sys as _s
        _s.path.insert(0, str(root))
        from eval.grader import formal_check, run_hidden
        ok, _ = run_hidden(case, ws)
        print(f"\nIndependent checks (the agent never saw these):")
        print(f"  hidden randomized reference test: {'PASS' if ok else 'FAIL'}")
        f = formal_check(ws)
        if f is not None:
            print(f"  formal proof of the final design: {'PROVEN' if f else 'NOT PROVEN'}")
    return 0 if st.status in ("fixed", "needs_info", "denied") else 1


if __name__ == "__main__":
    sys.exit(main())
