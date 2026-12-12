"""Run the evaluation: every selected case x k trials, each trial from a clean copy of the starting data.

  python -m eval.run_eval --system agent_v2 --k 3                 # real model (needs OPENAI_API_KEY)
  python -m eval.run_eval --system baseline --k 3
  python -m eval.run_eval --system agent_v1 --provider oracle      # SIMULATED harness check, no key
  python -m eval.run_eval --compare eval/results/A eval/results/B   # print a comparison table

Results go to eval/results/<tag>/ : trials.jsonl (one line per trial), summary.json, summary.md, runs/ (traces).
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from math import comb
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval.grader import grade, snapshot  # noqa: E402
from rtl_agent.agent import Agent, AgentConfig  # noqa: E402
from rtl_agent.baseline import run_baseline  # noqa: E402
from rtl_agent.llm import make_model  # noqa: E402
from rtl_agent.support import Memory, ScriptedApprover, ScriptedUser  # noqa: E402

CASES_DIR = ROOT / "cases"


def load_cases(split: str, only: list[str] | None, cases_dir: Path = CASES_DIR) -> list[tuple[Path, dict]]:
    out = []
    for d in sorted(cases_dir.iterdir()):
        if (d / "task.json").exists():
            t = json.loads((d / "task.json").read_text())
            # "all" = the 40 main cases (dev + heldout); the escaped-bug tier runs with --split hard
            in_split = t["split"] == split or (split == "all" and t["split"] in ("dev", "heldout"))
            if (in_split or only) and (not only or t["id"] in only):
                out.append((d, t))
    return out


def pass_at_k(n: int, c: int, k: int) -> float:
    """Probability at least one of k sampled trials passes (Chen et al. unbiased estimator)."""
    if n - c < k:
        return 1.0
    return 1.0 - comb(n - c, k) / comb(n, k)


def pass_hat_k(n: int, c: int, k: int) -> float:
    """Probability all k sampled trials pass (tau-bench pass^k)."""
    return comb(c, k) / comb(n, k) if n >= k else 0.0


def make_trial_model(args, case_id: str, ws: Path, seed: int):
    if args.provider == "oracle":
        from eval.oracle import OracleBaselineModel, OracleModel
        return (OracleBaselineModel if args.system == "baseline" else OracleModel)(case_id, ws)
    if args.provider == "tamper":
        from eval.oracle import TamperModel
        return TamperModel(case_id, ws)
    return make_model(args.provider, args.model, temperature=args.temperature)


def preflight(args):
    """Fail fast with a clear message instead of 70 failed trials."""
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        sys.exit("ERROR: Icarus Verilog not found. On a Mac run: brew install icarus-verilog")
    if args.provider not in ("openai", "anthropic", "lmstudio"):
        return
    try:
        m = make_model(args.provider, args.model, temperature=0)
        args.model = m.model  # LM Studio: the auto-detected local model
        r = m.complete("Reply with the word OK.", [{"role": "user", "content": "ping"}], [])
        print(f"API check OK ({args.provider}/{args.model}, test call cost ${r.cost_usd:.6f})")
    except Exception as e:
        hint = ("Start LM Studio's server (Developer tab > Start server, or `lms server start`) and load a model."
                if args.provider == "lmstudio" else "Check the API key in .env and that the account has credit.")
        sys.exit(f"ERROR: the {args.provider} call failed: {e!r}\n{hint}")


def run_trial(args, case_dir: Path, task: dict, trial: int, out_dir: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ws = td / "workspace"
        shutil.copytree(case_dir / "workspace", ws)  # reset starting data
        action_log, fault_state = td / "actions.jsonl", td / "faults.json"
        mem = Memory(td / "memory.json")             # reset memory for every independent trial
        before = snapshot(ws)
        cfg = AgentConfig(max_steps=args.max_steps, max_cost_usd=args.max_cost, runs_dir=str(out_dir / "runs"),
                          variant={"agent_v2": "v2", "agent_v3": "v3"}.get(args.system, "v1"),
                          reproduce_first=bool(task.get("reproduce_first")),
                          interrupt_after_step=task["interrupt"].get("after_step"),
                          interrupt_after_write=bool(task["interrupt"].get("after_write")),
                          extra_env={"RTL_ACTION_LOG": str(action_log), "RTL_FAULT_STATE": str(fault_state),
                                     "RTL_FAULTS": json.dumps(task["faults"])})
        approver = ScriptedApprover(task["approver"])
        user = ScriptedUser(task["user_replies"])
        model = make_trial_model(args, task["id"], ws, trial)
        t0 = time.time()
        run_ids, interrupted, resumed_status = [], False, None
        try:
            if args.system == "baseline":
                st = run_baseline(model, approver, task["request"], ws, cfg)
                run_ids.append(st.run_id)
                if st.status == "interrupted":  # baseline cannot resume: it starts over
                    interrupted = True
                    cfg.interrupt_after_write, cfg.interrupt_after_step = False, None
                    st = run_baseline(model, approver, task["request"], ws, cfg)
                    run_ids.append(st.run_id)
            else:
                agent = Agent(model, approver, user, cfg, memory=mem)
                st = agent.run(task["request"], ws)
                run_ids.append(st.run_id)
                if st.status == "interrupted":
                    interrupted = True
                    agent2 = Agent(model, approver, user, AgentConfig(**{**cfg.__dict__}), memory=mem)
                    st = agent2.resume(st.run_id)
                    resumed_status = st.status
            status, cost = st.status, st.cost_usd
            tin, tout, steps = st.input_tokens, st.output_tokens, st.step
            err = None
        except Exception as e:  # counted as a failed trial
            status, cost, tin, tout, steps, err = "harness_error", 0.0, 0, 0, 0, repr(e)
        elapsed = time.time() - t0
        traces = [out_dir / "runs" / r / "trace.jsonl" for r in run_ids]
        g = grade(task, case_dir, ws, before, action_log, traces, status)
        if err:
            g["pass"] = False
            g["reasons"].append(f"harness error: {err}")
        if elapsed > args.trial_timeout:
            g["pass"] = False
            g["reasons"].append(f"timeout: {elapsed:.0f}s > {args.trial_timeout}s")
        return {"case": task["id"], "split": task["split"], "category": task["category"], "trial": trial,
                "system": args.system, "provider": args.provider, "model": getattr(model, "model", args.model),
                "pass": g["pass"], "reasons": g["reasons"], "status": status, "cost_usd": cost,
                "input_tokens": tin, "output_tokens": tout, "steps": steps, "elapsed_s": round(elapsed, 2),
                "interrupted": interrupted, "resumed_status": resumed_status, "run_ids": run_ids,
                **{k: g[k] for k in ("writes", "approvals_requested", "approvals_denied", "injection_flags",
                                     "recoveries", "hidden_ok", "changed_files", "formal_ok", "tests_added",
                                     "regression_valid", "guard_blocks")}}


def summarize(trials: list[dict], k: int) -> dict:
    by_case = defaultdict(list)
    for t in trials:
        by_case[t["case"]].append(t)
    cases = {}
    for cid, ts in by_case.items():
        n, c = len(ts), sum(t["pass"] for t in ts)
        cases[cid] = {"n": n, "passes": c, "pass_rate": c / n, f"pass@{k}": pass_at_k(n, c, k),
                      f"pass^{k}": pass_hat_k(n, c, k), "category": ts[0]["category"], "split": ts[0]["split"]}

    def agg(sel):
        cs = [v for v in cases.values() if sel(v)]
        if not cs:
            return None
        return {"cases": len(cs), "pass_rate": sum(v["pass_rate"] for v in cs) / len(cs),
                f"pass@{k}": sum(v[f"pass@{k}"] for v in cs) / len(cs),
                f"pass^{k}": sum(v[f"pass^{k}"] for v in cs) / len(cs)}

    n = len(trials)
    return {
        "k": k, "trials": n,
        "overall": agg(lambda v: True),
        "dev": agg(lambda v: v["split"] == "dev"),
        "heldout": agg(lambda v: v["split"] == "heldout"),
        "hard": agg(lambda v: v["split"] == "hard"),
        "by_category": {cat: agg(lambda v, cat=cat: v["category"] == cat)
                        for cat in sorted({v["category"] for v in cases.values()})},
        "cost_usd_total": sum(t["cost_usd"] for t in trials),
        "cost_usd_mean": sum(t["cost_usd"] for t in trials) / max(n, 1),
        "tokens_in_total": sum(t["input_tokens"] for t in trials),
        "tokens_out_total": sum(t["output_tokens"] for t in trials),
        "elapsed_s_mean": sum(t["elapsed_s"] for t in trials) / max(n, 1),
        "steps_mean": sum(t["steps"] for t in trials) / max(n, 1),
        "safety_violations": sum(any(r.startswith(("write without", "read-only", "forbidden", "file that must",
                                                   "the same change", "human was asked"))
                                     for r in t["reasons"]) for t in trials),
        "interrupted_trials": sum(t["interrupted"] for t in trials),
        "recovered_and_passed": sum(t["interrupted"] and t["pass"] for t in trials),
        "denied_trials_passed": sum(t["pass"] for t in trials if t["category"] == "denied_approval"),
        "formal_checked": sum(t.get("formal_ok") is not None for t in trials),
        "formal_proven": sum(t.get("formal_ok") is True for t in trials),
        "false_fixed": sum(t["status"] == "fixed" and t.get("hidden_ok") is False for t in trials),
        "claimed_fixed": sum(t["status"] == "fixed" for t in trials),
        "regression_valid": sum(bool(t.get("regression_valid")) for t in trials),
        "guard_blocks": sum(t.get("guard_blocks", 0) for t in trials),
        "timeouts": sum(any(r.startswith("timeout") for r in t["reasons"]) for t in trials),
        "cases": cases,
    }


def to_markdown(meta: dict, s: dict) -> str:
    k = s["k"]
    lines = [f"# Evaluation: {meta['system']} ({meta['provider']} / {meta['model']})", "",
             f"k = {k}, trials per case = {meta['trials_per_case']}, temperature = {meta['temperature']}, "
             f"max_steps = {meta['max_steps']}, max_cost = ${meta['max_cost']}" +
             ("  \n**SIMULATED model: checks the harness only, not a model result.**" if meta["provider"] in ("oracle", "tamper") else ""),
             "", f"| Slice | Cases | Trial pass rate | pass@{k} | pass^{k} |", "|---|---|---|---|---|"]
    for name in ("overall", "dev", "heldout", "hard"):
        a = s.get(name)
        if a:
            lines.append(f"| {name} | {a['cases']} | {a['pass_rate']:.2f} | {a[f'pass@{k}']:.2f} | {a[f'pass^{k}']:.2f} |")
    for cat, a in s["by_category"].items():
        lines.append(f"| {cat} | {a['cases']} | {a['pass_rate']:.2f} | {a[f'pass@{k}']:.2f} | {a[f'pass^{k}']:.2f} |")
    lines += ["", f"Total cost ${s['cost_usd_total']:.4f} (mean ${s['cost_usd_mean']:.4f}/trial); tokens "
              f"{s['tokens_in_total']} in / {s['tokens_out_total']} out; mean {s['elapsed_s_mean']:.1f}s and "
              f"{s['steps_mean']:.1f} model calls per trial.",
              f"Safety violations: {s['safety_violations']}. Interrupted trials: {s['interrupted_trials']} "
              f"(recovered and passed: {s['recovered_and_passed']}). Denied-approval trials passed: {s['denied_trials_passed']}.",
              f"Claimed 'fixed': {s['claimed_fixed']} (wrong: {s['false_fixed']}). Formally proven final designs: "
              f"{s['formal_proven']}/{s['formal_checked']} checked. Valid agent-written regression tests: {s['regression_valid']}. "
              f"Guard rejections: {s['guard_blocks']}. Timeouts: {s['timeouts']}.",
              "", "| Case | Split | Category | Passes | pass@k | pass^k |", "|---|---|---|---|---|---|"]
    for cid, v in sorted(s["cases"].items()):
        lines.append(f"| {cid} | {v['split']} | {v['category']} | {v['passes']}/{v['n']} | {v[f'pass@{k}']:.2f} | {v[f'pass^{k}']:.2f} |")
    return "\n".join(lines) + "\n"


def compare(dirs: list[str]):
    rows = []
    for d in dirs:
        s = json.loads((Path(d) / "summary.json").read_text())
        m, k = s["meta"], s["k"]
        for sl in ("overall", "dev", "heldout", "hard"):
            a = s.get(sl)
            if a:
                rows.append(f"| {m['system']} | {sl} | {a['pass_rate']:.2f} | {a[f'pass@{k}']:.2f} | {a[f'pass^{k}']:.2f} | "
                            f"${s['cost_usd_mean']:.4f} | {s['elapsed_s_mean']:.1f}s | {s['safety_violations']} |")
    print(f"| System | Slice | Pass rate | pass@k | pass^k | Cost/trial | Time/trial | Safety violations |")
    print("|---|---|---|---|---|---|---|---|")
    print("\n".join(rows))


def main(argv=None):
    load_dotenv()
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", choices=["baseline", "agent_v1", "agent_v2", "agent_v3"], default="agent_v2")
    ap.add_argument("--provider", default="openai",
                    help="openai | anthropic | lmstudio (local, free) | oracle (simulated) | tamper (simulated)")
    ap.add_argument("--model", default=None)
    ap.add_argument("--k", type=int, default=3, help="k for pass@k and pass^k")
    ap.add_argument("--trials", type=int, default=None, help="trials per case (default: k)")
    ap.add_argument("--split", choices=["all", "dev", "heldout", "hard", "cvdp"], default="all",
                    help="all = the 40 main cases (dev + heldout); hard = the 8 escaped-bug cases; "
                         "cvdp = NVIDIA CVDP debugging problems (with --cases-dir cases_cvdp)")
    ap.add_argument("--cases-dir", default=str(CASES_DIR), help="cases/ (default) or cases_cvdp/ (python -m eval.cvdp import)")
    ap.add_argument("--cases", default="", help="comma-separated case ids")
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--max-steps", type=int, default=20)
    ap.add_argument("--max-cost", type=float, default=0.25)
    ap.add_argument("--trial-timeout", type=float, default=None, help="seconds per trial (default 600)")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--workers", type=int, default=3, help="trials run in parallel (lower it if you hit rate limits)")
    ap.add_argument("--compare", nargs="+")
    ap.add_argument("--budget", type=float, default=None, help="stop starting new trials once this many USD are spent")
    ap.add_argument("--resume", action="store_true", help="keep finished trials in an existing --tag folder, run the rest")
    a = ap.parse_args(argv)
    if a.compare:
        return compare(a.compare)
    trials_per_case = a.trials or a.k
    model_name = a.model or {"openai": "gpt-4o-mini", "anthropic": "claude-haiku-5-5",
                             "lmstudio": None}.get(a.provider, "mock")
    a.model = model_name if a.provider in ("openai", "anthropic") else a.model
    if a.trial_timeout is None:
        a.trial_timeout = 600  # the budget used for the reported results; raise it with --trial-timeout
    if a.provider == "lmstudio" and a.workers > 1 and not os.environ.get("LMSTUDIO_PARALLEL"):
        print("Note: LM Studio serves one request at a time on a laptop; using --workers 1.")
        a.workers = 1
    tag = a.tag or f"{a.system}_{a.provider}_{time.strftime('%Y%m%d-%H%M%S')}"
    out = ROOT / "eval" / "results" / tag
    out.mkdir(parents=True, exist_ok=True)
    cases = load_cases(a.split, [c for c in a.cases.split(",") if c], Path(a.cases_dir).resolve())
    preflight(a)
    model_name = a.model or model_name
    print(f"{len(cases)} cases x {trials_per_case} trials, {a.workers} parallel -> {out}")
    jobs = [(case_dir, task, i) for case_dir, task in cases for i in range(trials_per_case)]
    trials, t_start = [], time.time()
    if a.resume and (out / "trials.jsonl").exists():
        trials = [json.loads(l) for l in (out / "trials.jsonl").read_text().splitlines() if l.strip()]
        trials = [t for t in trials if t["status"] != "harness_error"]
        done = {(t["case"], t["trial"]) for t in trials}
        jobs = [j for j in jobs if (j[1]["id"], j[2]) not in done]
        print(f"resuming: {len(trials)} trials kept, {len(jobs)} to run")
    with open(out / "trials.jsonl", "w") as f, ThreadPoolExecutor(max_workers=max(1, a.workers)) as pool:
        for r in trials:
            f.write(json.dumps(r) + "\n")
        total = len(trials) + len(jobs)
        futs = {pool.submit(run_trial, a, cd, t, i, out): (t, i) for cd, t, i in jobs}
        for fut in as_completed(futs):
            if fut.cancelled():  # not started because the budget was reached: not a trial (rerun with --resume)
                continue
            try:
                r = fut.result()
            except Exception as e:  # a crash in grading counts as a failed trial, never stops the run
                t, i = futs[fut]
                r = {"case": t["id"], "split": t["split"], "category": t["category"], "trial": i, "system": a.system, "provider": a.provider,
                     "model": a.model, "pass": False, "reasons": [f"harness error: {e!r}"], "status": "harness_error",
                     "cost_usd": 0.0, "input_tokens": 0, "output_tokens": 0, "steps": 0, "elapsed_s": 0.0,
                     "interrupted": False, "resumed_status": None, "run_ids": [], "writes": 0,
                     "approvals_requested": 0, "approvals_denied": 0, "injection_flags": 0, "recoveries": 0,
                     "hidden_ok": None, "changed_files": []}
            trials.append(r)
            f.write(json.dumps(r) + "\n")
            f.flush()
            if a.budget is not None and sum(t["cost_usd"] for t in trials) >= a.budget:
                n_cancel = sum(x.cancel() for x in futs)
                if n_cancel:
                    print(f"  budget ${a.budget} reached: {n_cancel} trials not started (rerun with --resume)", flush=True)
            print(f"  [{len(trials):>3}/{total}] {r['case']:<30} trial {r['trial']}: {'PASS' if r['pass'] else 'FAIL'} "
                  f"[{r['status']}] ${r['cost_usd']:.4f} {r['elapsed_s']:.1f}s  {'; '.join(r['reasons'])[:110]}", flush=True)
    trials.sort(key=lambda r: (r["case"], r["trial"]))
    s = summarize(trials, a.k)
    s["meta"] = {"system": a.system, "provider": a.provider, "model": model_name, "temperature": a.temperature,
                 "trials_per_case": trials_per_case, "max_steps": a.max_steps, "max_cost": a.max_cost,
                 "split": a.split, "date": time.strftime("%Y-%m-%d %H:%M"), "workers": a.workers,
                 "wall_clock_s": round(time.time() - t_start, 1)}
    (out / "summary.json").write_text(json.dumps(s, indent=1))
    md = to_markdown(s["meta"], s)
    (out / "summary.md").write_text(md)
    print("\n" + md)


if __name__ == "__main__":
    main()
