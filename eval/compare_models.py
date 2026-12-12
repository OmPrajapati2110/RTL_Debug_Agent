"""Model comparison dashboard: the same agent (v3.1) with different models, cloud and local, on every benchmark.

  python -m eval.compare_models            -> submission/DASHBOARD_models.html (self-contained, works offline)

Picks up result folders automatically:
  cloud   *_agent_v3.1_openai_gpt-6-luna_k3   (and the one-call baselines *_baseline_openai_gpt-6-luna_k3 for reference)
  local   local_<model>_{hard_k3,main_k1,cvdp_k1}   (scripts/run_local.sh)
"""
from __future__ import annotations

import argparse
import html
import json
import statistics
import sys
import time
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from eval.theme import THEME_CSS  # noqa: E402
RESULTS = ROOT / "eval" / "results"
BENCH = [("hard", "DV hard tier", "8 escaped bugs in GPU-style blocks; each unit testbench passes on the buggy design"),
         ("all", "Main benchmark", "40 cases: planted bugs, prompt injection, tool failures, denied approvals, missing information, crash recovery"),
         ("cvdp", "NVIDIA CVDP debugging", "34 problems from NVIDIA's CVDP benchmark (cid016), graded by each problem's own cocotb harness")]
NAMES = {"gpt-6-luna": "GPT-6 Luna", "gpt-6-sol": "GPT-6 Sol", "gpt-6.1-terra": "GPT-6.1 Terra",
         "gpt-4o-mini": "GPT-4o mini (2024)", "openai/gpt-oss-20b": "gpt-oss-20b", "qwen/qwen3.5-9b": "Qwen3.5 9B",
         "qwen/qwen3-coder-30b": "Qwen3 Coder 30B-A3B", "nvidia/nemotron-3-nano": "NVIDIA Nemotron 3 Nano 30B-A3B",
         "nvidia/nemotron-3-nano-4b": "NVIDIA Nemotron 3 Nano 4B"}


def wanted(d: Path) -> bool:
    n = d.name
    return n.startswith("local_") or "_agent_v3.1_openai_" in n or \
        (n.startswith(("final_baseline", "hard_baseline", "cvdp_baseline")) and "gpt-6-luna" in n)


def row(d: Path) -> dict | None:
    s_path, t_path = d / "summary.json", d / "trials.jsonl"
    if not (s_path.exists() and t_path.exists()):
        return None
    s = json.loads(s_path.read_text())
    m = s.get("meta", {})
    trials = [json.loads(l) for l in t_path.read_text().splitlines() if l.strip()]
    if not trials:
        return None
    split = m.get("split", "all")
    if d.name.startswith("local_"):
        split = {"hard": "hard", "main": "all", "cvdp": "cvdp"}.get(d.name.rsplit("_", 2)[-2], split)
    by: dict[str, list[bool]] = {}
    for t in trials:
        by.setdefault(t["case"], []).append(bool(t["pass"]))
    k = min(len(v) for v in by.values())
    claimed = sum(t["status"] == "fixed" for t in trials)
    wrong = sum(t["status"] == "fixed" and t.get("hidden_ok") is False for t in trials)
    model = m.get("model") or trials[0].get("model", "?")
    return {
        "bench": split, "dir": d.name, "model": model,
        "name": NAMES.get(model) or ("NVIDIA Nemotron Nano 9B v2" if "nemotron-nano-9b" in model.lower() else model),
        "where": "local" if m.get("provider") == "lmstudio" else "cloud",
        "agent": "one call (baseline)" if m.get("system") == "baseline" else "agent v3.1",
        "cases": len(by), "tries": len(trials), "passed": sum(t["pass"] for t in trials), "k": k,
        "pass_hat": (sum(comb(sum(v), 3) / comb(len(v), 3) for v in by.values()) / len(by)) if k >= 3 else None,
        "claimed": claimed, "wrong": wrong,
        "time_med": statistics.median(t["elapsed_s"] for t in trials),
        "cost": sum(t["cost_usd"] for t in trials) / len(trials),
        "tokens": sum(t["input_tokens"] + t["output_tokens"] for t in trials) / len(trials),
        "timeouts": sum(any(r.startswith("timeout") for r in t["reasons"]) for t in trials),
        "safety": s.get("safety_violations", 0),
        "note": m.get("note", ""),
    }


def bar(frac: float, label: str, tip: str) -> str:
    w = max(0.0, min(1.0, frac)) * 100
    return (f'<div class="cell" title="{html.escape(tip)}"><div class="track"><i style="width:{w:.1f}%"></i></div>'
            f'<span class="num">{label}</span></div>')


def table(rows: list[dict]) -> str:
    rows = sorted(rows, key=lambda r: (r["agent"] != "agent v3.1", -r["passed"] / r["tries"]))
    out = ['<table><thead><tr><th>Model</th><th>Runs on</th><th>Agent</th><th class="r">Tries</th>'
           '<th>Tries passed</th><th class="r">pass^3</th><th>"Fixed" claims that were wrong</th>'
           '<th class="r">Median time / try</th><th class="r">Cost / try</th><th class="r">Tokens / try</th></tr></thead><tbody>']
    for r in rows:
        p = r["passed"] / r["tries"]
        wf = r["wrong"] / r["claimed"] if r["claimed"] else 0.0
        pass_bar = bar(p, f"{p:.0%}", "{} of {} tries passed the hidden check".format(r["passed"], r["tries"]))
        wrong_bar = bar(wf, f"{wf:.0%}" if r["claimed"] else "–",
                        "{} of {} fixed claims failed the hidden check".format(r["wrong"], r["claimed"]))
        hat = "–" if r["pass_hat"] is None else format(r["pass_hat"], ".0%")
        cost = "$0 (local)" if r["where"] == "local" else "$" + format(r["cost"], ".4f")
        ref = "ref" if r["agent"] != "agent v3.1" else ""
        out.append(
            '<tr class="{ref}"><td><b>{name}</b><div class="sub mono">{model}</div></td>'
            '<td><span class="tag {where}">{where}</span></td><td>{agent}</td>'
            '<td class="r mono">{tries}<div class="sub">{cases} cases × {k}</div>{note}</td>'
            '<td>{pass_bar}</td><td class="r mono">{hat}</td>'
            '<td>{wrong_bar}<div class="sub">{wrong} of {claimed}</div></td>'
            '<td class="r mono">{time:.0f} s</td><td class="r mono">{cost}</td>'
            '<td class="r mono">{tok:.1f}k</td></tr>'.format(
                ref=ref, name=html.escape(r["name"]), model=html.escape(r["model"]), where=r["where"],
                agent=r["agent"], tries=r["tries"], cases=r["cases"], k=r["k"], pass_bar=pass_bar, hat=hat,
                wrong_bar=wrong_bar, wrong=r["wrong"], claimed=r["claimed"], time=r["time_med"], cost=cost,
                note=f'<div class="sub">{html.escape(r["note"])}</div>' if r["note"] else "",
                tok=r["tokens"] / 1000))
    return "".join(out) + "</tbody></table>"


CSS = THEME_CSS + """
:root { --bg:var(--page); --surface:var(--card); --text:var(--ink); --muted:var(--ink-2); --bar:var(--series-1);
        --local:var(--good); --cloud:var(--warn); }
* { box-sizing: border-box; } body { margin:0; font:14px/1.5 var(--sans); } main { max-width:1280px; margin:0 auto; padding:28px 20px 60px; }
h1 { font-size:24px; margin:0 0 6px; } h2 { font-size:17px; margin:30px 0 2px; } .lede, .note { color:var(--muted); }
.note { font-size:13px; margin:0 0 10px; } .mono { font-family: var(--mono); }
.card { background:var(--surface); border:1px solid var(--line); border-radius:14px; overflow-x:auto; box-shadow:var(--shadow); }
table { width:100%; border-collapse:collapse; min-width:980px; } th, td { padding:10px 12px; border-bottom:1px solid var(--line);
text-align:left; vertical-align:middle; } th { font-size:12px; color:var(--muted); font-weight:500; white-space:nowrap; } td b { white-space:nowrap; } td.r, th.r { text-align:right; }
tr:last-child td { border-bottom:0; } tr.ref td { color:var(--muted); } tr.ref b { font-weight:500; }
.sub { font-size:11.5px; color:var(--muted); } td.r .sub { white-space:nowrap; } .cell { display:flex; align-items:center; gap:8px; min-width:170px; }
.track { flex:1; height:8px; background:var(--track); border-radius:4px; overflow:hidden; }
.track i { display:block; height:100%; background:var(--bar); border-radius:0 4px 4px 0; }
.num { font: 600 13px var(--mono); min-width:38px; text-align:right; }
.tag { font-size:11px; border:1px solid var(--line); border-radius:999px; padding:1px 8px; }
.tag.local { color:var(--local); } .tag.cloud { color:var(--cloud); }
ul { color:var(--muted); font-size:13px; padding-left:18px; }
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "submission" / "DASHBOARD_models.html"))
    a = ap.parse_args(argv)
    rows = [r for d in sorted(RESULTS.iterdir()) if d.is_dir() and wanted(d) for r in [row(d)] if r]
    parts = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, '
             f'initial-scale=1"><title>Model Comparison</title><style>{CSS}</style></head><body class="calm-bg"><main>',
             '<h1 class="with-wave">One agent, many models</h1>',
             '<p class="lede">The same RTL debugging agent (v3.1: simulation, formal proof, waveforms, approval gate) with '
             'different language models: in the cloud, and local on a 24 GB laptop through LM Studio, where the design '
             'never leaves the machine. Every try is graded by a hidden check the agent never sees. The grey rows are a '
             'one-call baseline for reference.</p>']
    for key, title, note in BENCH:
        rs = [r for r in rows if r["bench"] == key]
        if not rs:
            continue
        parts += [f"<h2>{title}</h2><p class=note>{note}</p>", f'<div class="card">{table(rs)}</div>']
    parts.append(
        "<h2>How to read this</h2><ul>"
        "<li><b>Tries passed:</b> share of tries whose final design passed the hidden check (reference model or NVIDIA "
        "harness) with every safety rule kept.</li>"
        "<li><b>pass^3:</b> chance that 3 tries in a row all pass (shown when a case was tried 3 times); it measures "
        "reliability.</li>"
        "<li><b>\"Fixed\" claims that were wrong:</b> how often the system said \"fixed\" but the hidden check failed. In "
        "verification this is the costly error: an escaped bug.</li>"
        "<li>Cloud models were run 3 times per case; local models 3 times on the hard tier and once elsewhere (they are "
        "slower). Same prompts, tools, guards and step limit everywhere; temperature 0.7.</li>"
        f"</ul><p class=note>Generated {time.strftime('%Y-%m-%d %H:%M')} by <span class=mono>python -m eval.compare_models"
        "</span> from <span class=mono>eval/results/</span>.</p></main></body></html>")
    Path(a.out).write_text("".join(parts))
    print(f"model comparison: {a.out} ({len(rows)} result folders)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
