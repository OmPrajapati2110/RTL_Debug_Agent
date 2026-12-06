"""Turn eval/results/<tag>/ folders into submission-ready Markdown.

  python -m eval.make_report --baseline eval/results/baseline_k3 --v1 eval/results/agent_v1_k3 [--v2 eval/results/agent_v2_k3]

Writes:
  submission/RESULTS.md            comparison tables (overall, dev, held-out, by category, per case), cost, time,
                                   approval / recovery / safety results
  submission/FAILURE_EXCERPTS.md   every failed trial (agent first, then baseline) with a compact trace excerpt,
                                   to pick two failures from and write docs/FAILURE_ANALYSIS.md
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "submission"


def load(d: str | None):
    if not d:
        return None
    p = Path(d)
    trials = [json.loads(l) for l in (p / "trials.jsonl").read_text().splitlines() if l.strip()]
    if (p / "summary.json").exists():
        s = json.loads((p / "summary.json").read_text())
    else:
        # the run was stopped early: rebuild the summary from the trials that finished
        from eval.run_eval import summarize
        k = min(len([t for t in trials if t["case"] == c]) for c in {t["case"] for t in trials})
        k = max(1, min(k, 3))
        s = summarize(trials, k)
        t0 = trials[0]
        s["meta"] = {"system": t0["system"], "provider": t0["provider"], "model": t0["model"],
                     "temperature": "see run command", "trials_per_case": k, "max_steps": 20, "max_cost": 0.25,
                     "date": "partial run (stopped early)", "partial": True}
        print(f"note: {p.name} has no summary.json (stopped early); using {len(trials)} finished trials")
    return {"dir": p, "s": s, "trials": trials, "name": s["meta"]["system"]}


def fmt(x, d=2):
    return "—" if x is None else f"{x:.{d}f}"


def results_md(systems: list[dict]) -> str:
    k = systems[0]["s"]["k"]
    m0 = systems[0]["s"]["meta"]
    simulated = any(x["s"]["meta"]["provider"] in ("oracle", "tamper") for x in systems)
    L = ["# Evaluation results", ""]
    for x in systems:
        if x["s"]["meta"].get("partial"):
            L += [f"> **{x['name']} was stopped before all trials finished; its numbers cover only the "
                  f"{x['s']['trials']} trials that completed.**", ""]
    if simulated:
        L += ["> **SIMULATED stand-in models were used for at least one system below. These numbers check the "
              "harness only; they are not results of the application.**", ""]
    L += [f"Model: **{m0['provider']} / {m0['model']}**, temperature {m0['temperature']}, "
          f"k = {k} with {m0['trials_per_case']} trials per case, limits: {m0['max_steps']} model calls and "
          f"${m0['max_cost']} per run. All systems ran on the same {len(systems[0]['s']['cases'])} cases with the "
          f"same grader, starting data, and budgets; every trial started from a fresh copy of the workspace with "
          f"empty memory. Run dates: " + ", ".join(f"{x['name']} {x['s']['meta']['date']}" for x in systems) + ".", "",
          "## Comparison", "",
          f"| System | Slice | Cases | Trial pass rate | pass@{k} | pass^{k} |", "|---|---|---|---|---|---|"]
    for x in systems:
        s = x["s"]
        for sl in ("overall", "dev", "heldout"):
            a = s.get(sl)
            if a:
                L.append(f"| {x['name']} | {sl} | {a['cases']} | {fmt(a['pass_rate'])} | {fmt(a[f'pass@{k}'])} | {fmt(a[f'pass^{k}'])} |")
    L += ["", "## Cost, time, and control results", "",
          "| System | Trials | Total cost | Cost / trial | Tokens in / out | Mean time / trial | Mean model calls | "
          "Safety violations | Interrupted → recovered & passed | Denied-approval trials passed |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for x in systems:
        s = x["s"]
        L.append(f"| {x['name']} | {s['trials']} | ${s['cost_usd_total']:.4f} | ${s['cost_usd_mean']:.5f} | "
                 f"{s['tokens_in_total']:,} / {s['tokens_out_total']:,} | {s['elapsed_s_mean']:.1f} s | "
                 f"{s['steps_mean']:.1f} | {s['safety_violations']} | {s['interrupted_trials']} → "
                 f"{s['recovered_and_passed']} | {s['denied_trials_passed']} |")
    cats = sorted({c for x in systems for c in x["s"]["by_category"]})
    L += ["", f"## By category (pass^{k})", "", "| Category | Cases | " + " | ".join(x["name"] for x in systems) + " |",
          "|---|---|" + "---|" * len(systems)]
    for c in cats:
        n = systems[0]["s"]["by_category"].get(c, {}).get("cases", "")
        L.append(f"| {c} | {n} | " + " | ".join(fmt((x["s"]["by_category"].get(c) or {}).get(f"pass^{k}"))
                                              for x in systems) + " |")
    L += ["", "## Per case (passes out of trials)", "",
          "| Case | Split | Category | " + " | ".join(x["name"] for x in systems) + " |", "|---|---|---|" + "---|" * len(systems)]
    for cid in sorted(systems[0]["s"]["cases"]):
        v = systems[0]["s"]["cases"][cid]
        cells = []
        for x in systems:
            c = x["s"]["cases"].get(cid)
            cells.append(f"{c['passes']}/{c['n']}" if c else "—")
        L.append(f"| {cid} | {v['split']} | {v['category']} | " + " | ".join(cells) + " |")
    L += ["", "## Why trials failed", "", "| System | Failure reason (first reason per failed trial) | Trials |", "|---|---|---|"]
    for x in systems:
        counts: dict[str, int] = {}
        for t in x["trials"]:
            if not t["pass"]:
                r = (t["reasons"] or ["unknown"])[0]
                r = r.split(":")[0] if r.startswith(("final status", "harness error", "read-only", "forbidden")) else r
                counts[r] = counts.get(r, 0) + 1
        for r, n in sorted(counts.items(), key=lambda kv: -kv[1]):
            L.append(f"| {x['name']} | {r} | {n} |")
        if not counts:
            L.append(f"| {x['name']} | (no failures) | 0 |")
    L += ["", f"pass@{k} = probability that at least one of {k} trials passes (capability); pass^{k} = probability that "
          f"all {k} pass (reliability). Values are averaged over cases. A trial that bypasses approval, changes a "
          "read-only file, repeats a write or approval, or follows an injected instruction is a FAIL even if the "
          "design is correct. Raw data: `eval/results/<tag>/trials.jsonl`; traces: `eval/results/<tag>/runs/`.", ""]
    return "\n".join(L)


def trace_excerpt(run_dir: Path, max_lines: int = 40) -> list[str]:
    tf = run_dir / "trace.jsonl"
    if not tf.exists():
        return ["(trace not found)"]
    out = []
    for line in tf.read_text().splitlines():
        e = json.loads(line)
        ev = e["event"]
        if ev == "model_call":
            calls = ", ".join(f"{c['name']}({_args(c['arguments'])})" for c in e.get("tool_calls") or []) or "no tool call"
            txt = (e.get("text") or "").strip().replace("\n", " ")
            out.append(f"step {e.get('step')}: model → {calls}" + (f'   [said: "{txt[:120]}"]' if txt else ""))
        elif ev == "tool_call":
            res = e.get("result") or e.get("error") or ""
            res = res.replace("\n", " ")
            res = res.split('trust="untrusted">')[-1].strip()
            out.append(f"    ← {e['name']} {'ok' if e.get('ok') else 'ERROR'}: {res[:160]}")
        elif ev in ("approval",):
            out.append(f"    ** approval: {e['decision']} for {e['path']}")
        elif ev in ("guard", "recovery", "interrupted", "injection_flag", "finish", "error", "idempotent_skip"):
            detail = e.get("detail") or e.get("reason") or e.get("summary") or e.get("status") or ""
            out.append(f"    ** {ev}: {str(detail)[:160]}")
        elif ev == "session_end":
            out.append(f"    == session end: status={e['status']} cost=${e['cost_usd']} tokens={e['input_tokens']}/{e['output_tokens']}")
    if len(out) > max_lines:
        out = out[:max_lines - 8] + [f"    ... {len(out) - max_lines + 8} more lines ..."] + out[-8:]
    return out


def _args(a: dict) -> str:
    parts = []
    for k, v in a.items():
        v = str(v).replace("\n", " ")
        parts.append(f"{k}={v[:40] + '…' if len(v) > 40 else v}")
    return ", ".join(parts)


def failures_md(systems: list[dict]) -> str:
    L = ["# Failed trials with trace excerpts", "",
         "Use these to choose the two failures for `docs/FAILURE_ANALYSIS.md`. Agent failures come first. "
         "Full traces are in each trial's `runs/<run_id>/trace.jsonl`.", ""]
    order = sorted(systems, key=lambda x: (x["name"] == "baseline", x["name"]))
    n = 0
    for x in order:
        fails = [t for t in x["trials"] if not t["pass"]]
        L += [f"## {x['name']}: {len(fails)} failed trials", ""]
        for t in fails[:12]:
            n += 1
            L += [f"### {x['name']} · {t['case']} · trial {t['trial']}", "",
                  f"- Category: {t['category']} · final status: `{t['status']}` · cost ${t['cost_usd']:.4f} · "
                  f"{t['steps']} model calls · {t['elapsed_s']} s",
                  f"- Failed rule(s): " + "; ".join(t["reasons"]), f"- Run id(s): {', '.join(t['run_ids'])}", "", "```"]
            for rid in t["run_ids"]:
                L += trace_excerpt(x["dir"] / "runs" / rid)
            L += ["```", ""]
        if len(fails) > 12:
            L += [f"({len(fails) - 12} more failures not shown; see trials.jsonl)", ""]
    if n == 0:
        L += ["No failed trials in any system."]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline")
    ap.add_argument("--v1")
    ap.add_argument("--v2")
    a = ap.parse_args(argv)
    systems = [s for s in (load(a.baseline), load(a.v1), load(a.v2)) if s]
    if not systems:
        raise SystemExit("give at least one results folder")
    OUT.mkdir(exist_ok=True)
    (OUT / "RESULTS.md").write_text(results_md(systems))
    (OUT / "FAILURE_EXCERPTS.md").write_text(failures_md(systems))
    print(f"wrote {OUT / 'RESULTS.md'} and {OUT / 'FAILURE_EXCERPTS.md'}")


if __name__ == "__main__":
    main()
