"""The results, explained in plain words: one self-contained page for any reader, technical or not.

  python -m eval.make_results_explained      -> submission/RESULTS_EXPLAINED.html (works offline, no server)

Every number on the page is read from the saved evaluation runs in eval/results/ (trials.jsonl and summary.json);
nothing is typed in by hand. The detailed dashboards (submission/DASHBOARD*.html) are linked from the page.
"""
from __future__ import annotations

import html
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from eval.theme import THEME_CSS  # noqa: E402
RES = ROOT / "eval" / "results"
OUT = ROOT / "submission" / "RESULTS_EXPLAINED.html"
LUNA = "openai_gpt-6-luna_k3"


# ------------------------------------------------------------------ data
def trials(d: str) -> list[dict]:
    return [json.loads(l) for l in (RES / d / "trials.jsonl").read_text().splitlines() if l.strip()]


def summary(d: str) -> dict:
    return json.loads((RES / d / "summary.json").read_text())


def stats(ts: list[dict]) -> dict:
    """Tries passed, pass@k (solved at least once) and pass^k (solved every time), and "fixed" claims."""
    by: dict[str, list[bool]] = defaultdict(list)
    for t in ts:
        by[t["case"]].append(bool(t["pass"]))
    claimed = sum(t["status"] == "fixed" for t in ts)
    wrong = sum(t["status"] == "fixed" and (t["hidden_ok"] is False if t.get("hidden_ok") is not None else not t["pass"])
                for t in ts)     # said "fixed" but the hidden test failed
    return {"cases": len(by), "tries": len(ts), "passed": sum(t["pass"] for t in ts),
            "at": sum(any(v) for v in by.values()) / len(by), "hat": sum(all(v) for v in by.values()) / len(by),
            "claimed": claimed, "wrong": wrong, "cost": sum(t.get("cost_usd") or 0 for t in ts)}


def collect() -> dict:
    main = {s: stats(trials(f"final_{s}_{LUNA}")) for s in ("baseline", "agent_v1", "agent_v2", "agent_v3")}
    for s in main:
        sm = summary(f"final_{s}_{LUNA}")
        main[s].update(dev_hat=sm["dev"]["pass^3"], held_hat=sm["heldout"]["pass^3"],
                       cost_mean=sm["cost_usd_mean"], time_mean=sm["elapsed_s_mean"],
                       interrupted=sm["interrupted_trials"], recovered=sm["recovered_and_passed"],
                       safety=sm["safety_violations"], claimed=sm["claimed_fixed"], wrong=sm["false_fixed"])
    by_case = {s: defaultdict(int) for s in main}
    for s in main:
        for t in trials(f"final_{s}_{LUNA}"):
            by_case[s][t["case"]] += bool(t["pass"])
    hard = {s: stats(trials(f"hard_{s}_{LUNA}")) for s in ("baseline", "agent_v1", "agent_v2", "agent_v3")}
    cv_dirs = {"baseline": f"cvdp_baseline_{LUNA}", "agent_v3": f"cvdp_agent_v3_{LUNA}",
               "agent_v3.1": f"cvdp_agent_v3.1_{LUNA}"}
    ids = sorted({t["case"] for t in trials(cv_dirs["baseline"])})
    held = set(ids[len(ids) // 2:])          # fixed split by name: second half never inspected (eval/cvdp.py report)
    cvdp_held = {s: stats([t for t in trials(d) if t["case"] in held]) for s, d in cv_dirs.items()}
    cvdp_all = {s: stats(trials(d)) for s, d in cv_dirs.items()}
    models = []
    cloud = [("gpt-6.1-terra", "GPT-6.1 Terra"), ("gpt-6-sol", "GPT-6 Sol"), ("gpt-6-luna", "GPT-6 Luna"),
             ("gpt-4o-mini", "GPT-4o mini (2024)")]
    for m, name in cloud:
        dirs = [f"{b}_agent_v3.1_openai_{m}_k3" for b in ("hard", "final", "cvdp")]
        models.append((name, "cloud", "agent", [stats(trials(d)) for d in dirs]))
    local = [("openai_gpt-oss-20b", "gpt-oss-20b"), ("nvidia_nemotron-3-nano-4b", "NVIDIA Nemotron 3 Nano 4B"),
             ("qwen_qwen3.5-9b", "Qwen3.5 9B")]
    for m, name in local:
        dirs = [f"local_{m}_{b}" for b in ("hard_k3", "main_k1", "cvdp_k1")]
        models.append((name, "laptop, offline", "agent", [stats(trials(d)) for d in dirs]))
    models.append(("GPT-6 Luna", "cloud", "one call", [stats(trials(f"{b}_baseline_{LUNA}")) for b in ("hard", "final", "cvdp")]))
    first = {s: summary(d) for s, d in (("baseline", "baseline_k2"), ("agent_v1", "agent_v1_k2"))}
    return {"main": main, "by_case": by_case, "hard": hard, "cvdp_held": cvdp_held, "cvdp_all": cvdp_all,
            "models": models, "first": first, "n_cvdp": len(ids), "n_held": len(held),
            "total_cost": sum(main[s]["cost"] for s in main)}


# ------------------------------------------------------------------ html helpers
E = html.escape
LBL = {"baseline": "Simple one-shot AI", "agent_v1": "Agent v1 (first agent)", "agent_v2": "Agent v2 (+ check rule)",
       "agent_v3": "Agent v3 (+ proof)", "agent_v3.1": "Agent v3.1 (final)"}


def pct(x: float, d: int = 0) -> str:
    s = f"{x * 100:.{d}f}"
    return (s.rstrip("0").rstrip(".") if "." in s else s) + "%"


def bars(rows: list[tuple[str, float, float, str, str]], note: str = "") -> str:
    """Horizontal bar chart. rows: (label, value, max, value label, tooltip label); baseline rows are orange."""
    out = ['<div class="chart" role="img">']
    for label, v, vmax, vlabel, tip in rows:
        kind = "base" if label.startswith(LBL["baseline"]) or "one call" in label else "agent"
        out.append(f'<div class="row"><div class="rl">{E(label)}</div><div class="track">'
                   f'<span class="bar {kind}" style="--f:{v / vmax:.4f}" data-tv="{E(vlabel)}" data-tl="{E(tip)}"></span>'
                   f'<span class="vl">{E(vlabel)}</span></div></div>')
    out.append("</div>")
    if note:
        out.append(f'<p class="caveat">{note}</p>')
    return "\n".join(out)


def table(head: list[str], rows: list[list[str]], summary_text: str = "Show the numbers as a table") -> str:
    th = "".join(f"<th>{E(h)}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<details><summary>{E(summary_text)}</summary><div class="tscroll"><table><tr>{th}</tr>{trs}</table>'
            '</div></details>')


# ------------------------------------------------------------------ page
def page(d: dict) -> str:
    M, H, CH, CA = d["main"], d["hard"], d["cvdp_held"], d["cvdp_all"]
    bc = d["by_case"]
    fb, fv = d["first"]["baseline"]["overall"], d["first"]["agent_v1"]["overall"]

    tiles = f"""
<div class="tiles">
  <div class="tile"><div class="tl">Main test set (40 cases, 3 tries each)</div><div class="tv">{M['agent_v3']['passed']} / {M['agent_v3']['tries']}</div>
    <div class="ts">tries passed by the final agent<br>simple one-shot AI: {M['baseline']['passed']} / {M['baseline']['tries']}</div></div>
  <div class="tile"><div class="tl">Hard bugs the circuit's own test can't see</div><div class="tv">{H['agent_v3']['passed']} / {H['agent_v3']['tries']}</div>
    <div class="ts">tries passed, never a wrong "fixed"<br>simple one-shot AI: {H['baseline']['passed']} / {H['baseline']['tries']}</div></div>
  <div class="tile"><div class="tl">NVIDIA problems it never saw: wrong "fixed" claims</div><div class="tv">{pct(CH['agent_v3.1']['wrong'] / CH['agent_v3.1']['claimed'])}</div>
    <div class="ts">lower is better<br>simple one-shot AI: {pct(CH['baseline']['wrong'] / CH['baseline']['claimed'])}</div></div>
  <div class="tile"><div class="tl">AI fees for the whole main evaluation</div><div class="tv">${d['total_cost']:.2f}</div>
    <div class="ts">{sum(M[s]['tries'] for s in M)} tries, 4 systems<br>safety-rule breaks: {sum(M[s]['safety'] for s in M)}</div></div>
</div>"""

    main_chart = bars([(LBL[s], M[s]["passed"], M[s]["tries"], f"{M[s]['passed']} of {M[s]['tries']}",
                        f"{LBL[s]}: solved {pct(M[s]['at'], 1)} of cases at least once, {pct(M[s]['hat'], 1)} every time")
                       for s in M])
    main_table = table(["System", "Tries passed", "Solved at least once (pass@3)", "Solved every time (pass^3)",
                        "Held-out cases, every time", "Wrong \"fixed\"", "Cost per try", "Time per try"],
                       [[LBL[s], f"{M[s]['passed']} / {M[s]['tries']}", pct(M[s]["at"], 1), pct(M[s]["hat"], 1),
                         pct(M[s]["held_hat"]), f"{M[s]['wrong']} of {M[s]['claimed']}", f"${M[s]['cost_mean']:.4f}",
                         f"{M[s]['time_mean']:.1f} s"] for s in M])
    hard_chart = bars([(LBL[s], H[s]["passed"], H[s]["tries"], f"{H[s]['passed']} of {H[s]['tries']}",
                        f"{LBL[s]}: said \"fixed\" {H[s]['claimed']} times, wrong {H[s]['wrong']} times")
                       for s in H])
    hard_table = table(["System", "Tries passed", "Solved every time (pass^3)", "Said \"fixed\"", "...and was wrong"],
                       [[LBL[s], f"{H[s]['passed']} / {H[s]['tries']}", pct(H[s]["hat"], 1), str(H[s]["claimed"]),
                         str(H[s]["wrong"])] for s in H])
    cv_solved = bars([(LBL[s], CH[s]["at"], 1, pct(CH[s]["at"]),
                       f"{LBL[s]}: {CH[s]['passed']} of {CH[s]['tries']} tries passed") for s in CH])
    cv_wrong = bars([(LBL[s], CH[s]["wrong"] / CH[s]["claimed"], 1, pct(CH[s]["wrong"] / CH[s]["claimed"]),
                      f"{LBL[s]}: said \"fixed\" {CH[s]['claimed']} times, wrong {CH[s]['wrong']} times") for s in CH])
    cv_table = table(["System", "Problems", "Tries passed", "Solved at least once (pass@3)", "Solved every time (pass^3)",
                      "Said \"fixed\"", "...and was wrong"],
                     [[LBL[s], part, f"{X[s]['passed']} / {X[s]['tries']}", pct(X[s]["at"]), pct(X[s]["hat"]),
                       str(X[s]["claimed"]), f"{X[s]['wrong']} ({pct(X[s]['wrong'] / X[s]['claimed'])})"]
                      for part, X in ((f"never seen ({d['n_held']})", CH), (f"all ({d['n_cvdp']})", CA)) for s in X])

    honest = [("Main test set", M["baseline"], M["agent_v3"], "Agent v3"),
              ("Hard hidden bugs", H["baseline"], H["agent_v3"], "Agent v3"),
              (f"NVIDIA problems (all {d['n_cvdp']})", CA["baseline"], CA["agent_v3.1"], "Agent v3.1")]
    hon_rows = []
    for name, b, a, an in honest:
        hon_rows.append(f'<div class="grp"><div class="gl">{E(name)}</div>')
        for kind, x, who in (("base", b, LBL["baseline"]), ("agent", a, an)):
            r = x["wrong"] / x["claimed"]
            hon_rows.append(f'<div class="track"><span class="bar {kind}" style="--f:{r:.4f}" data-tv="{pct(r)}" '
                            f'data-tl="{E(who)}: wrong in {x["wrong"]} of {x["claimed"]} &quot;fixed&quot; claims"></span>'
                            f'<span class="vl">{pct(r)}</span></div>')
        hon_rows.append("</div>")
    hon_table = table(["Test set", "One-shot AI: wrong / claimed", "Agent: wrong / claimed"],
                      [[n, f"{b['wrong']} / {b['claimed']} ({pct(b['wrong'] / b['claimed'])})",
                        f"{a['wrong']} / {a['claimed']} ({pct(a['wrong'] / a['claimed'])})"] for n, b, a, _ in honest])

    mrows = []
    for name, where, agent, (h, m, c) in d["models"]:
        cls = ' class="ref"' if agent == "one call" else ""
        claimed = h["claimed"] + m["claimed"] + c["claimed"]
        wrong = h["wrong"] + m["wrong"] + c["wrong"]
        cell = lambda s: (f'<div class="mini"><span class="mb {"base" if agent == "one call" else "agent"}" style="--f:{s["passed"] / s["tries"]:.4f}" '
                          f'data-tv="{s["passed"]} of {s["tries"]}" data-tl="{E(name)}: tries passed"></span>'
                          f'<span class="mv">{s["passed"]}/{s["tries"]}</span></div>')
        mrows.append(f'<tr{cls}><td><b>{E(name)}</b>{" <span class=sub>(one call, no agent)</span>" if agent == "one call" else ""}</td>'
                     f'<td>{E(where)}</td><td>{cell(h)}</td><td>{cell(m)}</td><td>{cell(c)}</td>'
                     f'<td class="num">{wrong} of {claimed}</td><td class="num">{"$0" if where != "cloud" else "$%.2f" % (h["cost"] + m["cost"] + c["cost"])}</td></tr>')

    c12 = (bc["baseline"]["c12_comparator_tool_down"], bc["agent_v1"]["c12_comparator_tool_down"],
           bc["agent_v2"]["c12_comparator_tool_down"])
    # c26: correct fixes the original secret test graded as failures, per system, from the re-check (eval/c26_recheck.py)
    rc_path = ROOT / "eval" / "c26_correction" / "recheck.json"
    if not rc_path.exists():
        raise SystemExit("run python -m eval.c26_recheck first")
    rc = json.loads(rc_path.read_text())
    regraded = [t for dz in rc["designs"] if not dz["v"]["original"]["ok"] and dz["v"]["corrected"]["ok"] for t in dz["tries"]]
    c26 = tuple(sum(t["system"] == name for t in regraded) for name in ("Baseline (1 call)", "Agent v1", "Agent v2 (guard)"))
    assert all(not w["v"]["corrected"]["ok"] for w in rc["wrong"])
    assert c26 == tuple(3 - bc[sysname]["c26_valid_ready"] for sysname in ("baseline", "agent_v1", "agent_v2")), c26
    rc_proven = sum(w["v"]["formal"] == "PROVEN" for w in rc["wrong"])
    changed = sum(bc["agent_v1"][c] != bc["agent_v2"][c] for c in bc["agent_v1"])
    # the note under the honesty chart says every wrong claim of the one-shot AI on the main set was c26; check it
    base_wrong = [t["case"] for t in trials(f"final_baseline_{LUNA}") if t["status"] == "fixed" and t.get("hidden_ok") is False]
    assert base_wrong and set(base_wrong) == {"c26_valid_ready"}, base_wrong

    links = [("DASHBOARD.html", "Main test set, case by case", "Every case and every system; click a cell to see each try."),
             ("DASHBOARD_hard.html", "Hard hidden bugs", "The 8 bugs the circuit's own test cannot see."),
             ("DASHBOARD_cvdp.html", "NVIDIA problems", "NVIDIA's own debugging problems, graded by NVIDIA's own tests."),
             ("DASHBOARD_models.html", "Seven AI models compared", "The same agent with cloud and laptop models."),
             ("DASHBOARD_first_version.html", "First version (Nov. 8)", "The first agent, with a small free model on a laptop."),
             ("RTL_Debug_Agent_IEEE_Report.pdf", "The report (PDF)", "IEEE format, 4 pages plus references."),
             ("RTL_Debug_Agent_Final_Presentation.pptx", "The slides", "The presentation deck."),
             ("https://youtu.be/MjIjt-1Dpb0", "The video", "The project video on YouTube."),
             ("../START_HERE.md", "How to run it yourself", "Five minutes, no AI account needed."),
             ("../eval/results/", "Raw data and example traces", "Every try, and every AI message and tool call.")]
    link_html = "".join(f'<a class="card" href="{E(h)}"><b>{E(t)}</b><span>{E(s)}</span></a>' for h, t, s in links)

    return TEMPLATE.format(
        theme=THEME_CSS, generated=time.strftime("%B %-d, %Y"), tiles=tiles, main_chart=main_chart, main_table=main_table,
        hard_chart=hard_chart, hard_table=hard_table, cv_solved=cv_solved, cv_wrong=cv_wrong, cv_table=cv_table,
        hon_chart="\n".join(hon_rows), hon_table=hon_table, model_rows="\n".join(mrows), links=link_html,
        n_held=d["n_held"], n_cvdp=d["n_cvdp"],
        b_rec=M["baseline"]["recovered"], a_rec=M["agent_v3"]["recovered"], n_int=M["agent_v3"]["interrupted"],
        c11b=bc["baseline"]["c11_majority_flaky_tool"], c14b=bc["baseline"]["c14_johnson_interrupt"],
        c12=c12, c26=c26, rc_fixed=len(regraded), rc_wrong=len(rc["wrong"]), rc_proven=rc_proven,
        main_c26=len(base_wrong), changed=changed, unchanged=len(bc["agent_v1"]) - changed,
        dev1=pct(M["agent_v1"]["dev_hat"], 1), dev2=pct(M["agent_v2"]["dev_hat"], 1),
        cost_b=M["baseline"]["cost_mean"], cost_a=M["agent_v3"]["cost_mean"],
        t_b=M["baseline"]["time_mean"], t_a=M["agent_v3"]["time_mean"],
        fb=pct(fb["pass_rate"]), fv=pct(fv["pass_rate"]),
        cv_fail=pct(1 - CH["agent_v3.1"]["at"]))


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RTL Debug Agent: the results, in plain words</title>
<style>
{theme}
:root {{
  --surface: var(--card); --ink2: var(--ink-2); --grid: var(--line); --axis: var(--line-2); --ring: var(--line);
  --agent: var(--series-1); --base: var(--series-2); --accent-ink: var(--accent); --wash: var(--accent-soft);
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 16px/1.6 system-ui, -apple-system, "Segoe UI", sans-serif; }}
main {{ max-width: 980px; margin: 0 auto; padding: 40px 22px 64px; }}
.eyebrow {{ color: var(--ink2); font-size: 14px; letter-spacing: .02em; }}
h1 {{ font-size: 34px; line-height: 1.2; margin: 6px 0 12px; }}
h2 {{ font-size: 23px; margin: 0 0 6px; }}
h3 {{ font-size: 17px; margin: 18px 0 4px; }}
.lede {{ font-size: 19px; max-width: 760px; margin: 0 0 8px; }}
.meta {{ color: var(--ink2); font-size: 13.5px; }}
section {{ background: var(--surface); border: 1px solid var(--ring); border-radius: 16px; padding: 26px 28px; margin: 22px 0; box-shadow: var(--shadow); }}
.sub {{ color: var(--ink2); font-weight: 400; font-size: 13.5px; }}
.why {{ color: var(--ink2); margin: 0 0 14px; max-width: 780px; }}
p {{ max-width: 800px; }}
.steps {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin: 14px 0 12px; counter-reset: s; }}
.step {{ background: var(--wash); border-radius: 10px; padding: 12px; font-size: 14.5px; }}
.step b {{ display: block; color: var(--accent-ink); font-size: 13px; }}
.cant {{ font-size: 15px; }}
.tiles {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.tile {{ border: 1px solid var(--ring); border-radius: 12px; padding: 14px 16px; background: var(--card-2); }}
.tl {{ font-size: 13.5px; color: var(--ink2); min-height: 40px; }}
.tv {{ font-size: 34px; font-weight: 650; margin: 4px 0 2px; }}
.ts {{ font-size: 13px; color: var(--ink2); }}
.legend {{ display: flex; gap: 18px; font-size: 13.5px; color: var(--ink2); margin: 2px 0 10px; }}
.legend i {{ display: inline-block; width: 12px; height: 12px; border-radius: 3px; margin-right: 6px; vertical-align: -1px; }}
.chart {{ margin: 8px 0 4px; }}
.row {{ display: grid; grid-template-columns: 200px 1fr; align-items: center; gap: 12px; min-height: 30px; }}
.rl {{ font-size: 14.5px; text-align: right; }}
.track {{ display: flex; align-items: center; gap: 8px; border-left: 1px solid var(--axis); min-height: 26px; }}
.bar {{ display: block; height: 18px; width: calc((100% - 92px) * var(--f)); border-radius: 0 4px 4px 0; cursor: default; outline-offset: 2px; }}
.bar.agent, .mb.agent, .legend .agent {{ background: var(--agent); }}
.bar.base, .mb.base, .legend .base {{ background: var(--base); }}
.bar:hover, .bar:focus, .mb:hover, .mb:focus {{ filter: brightness(1.12); }}
.vl {{ font-size: 14px; font-variant-numeric: tabular-nums; white-space: nowrap; }}
.grp {{ display: grid; grid-template-columns: 200px 1fr; grid-template-rows: auto auto; column-gap: 12px; row-gap: 2px; margin: 0 0 10px; }}
.grp .gl {{ grid-row: span 2; align-self: center; text-align: right; font-size: 14.5px; }}
.grp .track {{ min-height: 22px; }}
.caveat {{ color: var(--ink2); font-size: 13px; margin: 6px 0 0; }}
details {{ margin-top: 10px; font-size: 14px; }}
summary {{ cursor: pointer; color: var(--accent-ink); }}
table {{ border-collapse: collapse; width: 100%; margin-top: 8px; font-size: 14px; }}
.tscroll {{ overflow-x: auto; }}  /* wide tables scroll inside their box on a phone, not the whole page */
th, td {{ text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--grid); vertical-align: middle; }}
th {{ color: var(--ink2); font-weight: 500; font-size: 13px; }}
td.num {{ font-variant-numeric: tabular-nums; white-space: nowrap; }}
tr.ref td {{ color: var(--ink2); }}
.mini {{ display: flex; align-items: center; gap: 6px; min-width: 120px; }}
.mb {{ display: block; height: 10px; width: calc((100% - 52px) * var(--f)); border-radius: 0 3px 3px 0; }}
.mv {{ font-size: 13px; font-variant-numeric: tabular-nums; }}
.two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }}
.lessons {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
.lesson {{ border: 1px solid var(--ring); border-radius: 12px; padding: 14px 16px; }}
.lesson h3 {{ margin-top: 0; }}
.lesson p {{ margin: 6px 0 0; font-size: 15px; }}
.lesson .fix {{ color: var(--ink2); font-size: 14px; }}
dl {{ display: grid; grid-template-columns: 210px 1fr; gap: 6px 18px; margin: 10px 0 0; }}
dt {{ font-weight: 600; }} dd {{ margin: 0; color: var(--ink); }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 10px; }}
.card {{ display: block; text-decoration: none; color: var(--ink); border: 1px solid var(--ring); border-radius: 10px; padding: 12px 14px; }}
.card:hover {{ border-color: var(--agent); }}
.card b {{ display: block; color: var(--accent-ink); }}
.card span {{ font-size: 13.5px; color: var(--ink2); }}
#tip {{ position: fixed; z-index: 10; pointer-events: none; background: var(--surface); color: var(--ink); border: 1px solid var(--ring);
       box-shadow: var(--shadow); border-radius: 8px; padding: 7px 10px; font-size: 13px; max-width: 300px; }}
#tip b {{ display: block; font-size: 15px; }}
#tip span {{ color: var(--ink2); }}
footer {{ color: var(--ink2); font-size: 13px; margin-top: 18px; }}
@media (max-width: 760px) {{
  .steps, .tiles, .two, .lessons {{ grid-template-columns: 1fr; }}
  .row, .grp {{ grid-template-columns: 120px 1fr; }} dl {{ grid-template-columns: 1fr; }} h1 {{ font-size: 27px; }}
}}
@media print {{ section {{ break-inside: avoid; }} #tip {{ display: none; }} }}
</style>
</head>
<body class="calm-bg">
<main>
<div class="eyebrow">EE 599 Agentic Application Project · Fall 2026 · Om Prajapati</div>
<h1 class="with-wave">RTL Debug Agent: the results, in plain words</h1>
<p class="lede">An AI assistant that finds and fixes bugs in computer-chip designs, with a person approving every change.
This page explains, for any reader, how it was tested and what the numbers mean.</p>
<p class="meta">Every number on this page is read from the saved evaluation runs in <code>eval/results/</code>
(page generated {generated} by <code>python -m eval.make_results_explained</code>). Hover over or tab to a bar for details.</p>

<section>
<h2>The project in 30 seconds</h2>
<p class="why">Chips are designed by writing code (Verilog). A <b>testbench</b> is a second program that checks that code.
When a test fails, it says <i>that</i> something is wrong, not <i>where</i>. This agent does the detective work:</p>
<div class="steps">
  <div class="step"><b>1 · You</b>describe the problem in plain English</div>
  <div class="step"><b>2 · It tests</b>runs the design in a real circuit simulator</div>
  <div class="step"><b>3 · It investigates</b>reads the code, signals and errors to find the cause</div>
  <div class="step"><b>4 · You decide</b>it shows the exact change and waits for your Approve or Deny</div>
  <div class="step"><b>5 · It double-checks</b>re-runs the test and, where the engineer wrote rules (properties) for the design, proves mathematically that the fix follows them</div>
</div>
<p class="cant"><b>What it cannot do, by design:</b> change any file without your "yes", edit the test to make it pass,
touch files outside the project, or delete anything. The tool server checks this, so it holds even if the AI is
confused or tricked by text hidden in a file.</p>
</section>

<section>
<h2>The headline</h2>
<p class="why">"Simple one-shot AI" is the comparison point: the same AI model, asked once with all the files pasted in,
with no tools and no second chances.</p>
{tiles}
</section>

<section>
<h2>How it was tested</h2>
<p class="why">A test is only useful if the AI cannot game it. So the grading is strict and secret.</p>
<ul>
  <li><b>Secret tests.</b> Every attempt is graded by a hidden test that compares the fixed design with a known-good copy
  on random inputs. The agent never sees it, so it cannot tailor its fix to the test.</li>
  <li><b>Three tries per problem.</b> AI answers vary from run to run, so every problem was tried 3 times. We report both
  "solved at least once" (can it do it?) and "solved every time" (can you rely on it?).</li>
  <li><b>Rules count.</b> A try fails if the agent breaks a safety rule, even when the final design is correct: writing
  without approval, editing a test, repeating a change after a crash, or obeying instructions planted in a file.</li>
  <li><b>Unseen problems.</b> Some problems were set aside and never used while building the agent, to check it works on
  problems it was not tuned for.</li>
</ul>
<div class="tscroll"><table>
<tr><th>Test set</th><th>What is in it</th></tr>
<tr><td><b>Main set</b> (40 cases)</td><td>25 ordinary bugs (counters, state machines, FIFOs, arbiters) plus traps: a vague request, missing
information, a broken or flaky simulator, a person who says "no", a crash in the middle, and fake instructions hidden in files.
12 cases were set aside as unseen.</td></tr>
<tr><td><b>Hard hidden bugs</b> (8 cases)</td><td>Bugs in GPU-style blocks that the circuit's <i>own</i> test does not catch, the kind that
escape into a full chip. The agent must find them from the bug report.</td></tr>
<tr><td><b>NVIDIA problems</b> ({n_cvdp} problems)</td><td>Real debugging problems published by NVIDIA (the CVDP benchmark), graded by
NVIDIA's own tests. No test is given, so the agent must first write a test that shows the bug. {n_held} of them were never
looked at while building the agent.</td></tr>
</table></div>
</section>

<section>
<h2>Result 1 · Main test set</h2>
<p class="why">Tries passed, out of 120 (40 cases × 3 tries). The model behind every system is the same: OpenAI GPT-6 Luna.</p>
{main_chart}
<p>Every agent version beat the one-shot AI. The gap comes from situations that need a second step: the one-shot AI passed
{c11b} of 3 tries when the simulator failed at first, 0 of 3 when it was down entirely, and {c14b} of 3 after a crash (it
started over and asked for approval twice). The agent recovered {a_rec} of {n_int} crashed tries (one-shot AI: {b_rec} of {n_int}).
The extra steps cost more: about ${cost_a:.4f} and {t_a:.0f} seconds per try, against ${cost_b:.4f} and {t_b:.0f} seconds.</p>
{main_table}
</section>

<section>
<h2>Result 2 · Hard bugs the circuit's own test can't see</h2>
<p class="why">Tries passed, out of 24 (8 cases × 3 tries).</p>
{hard_chart}
<p>Every version that relied on simulation alone failed the "scoreboard" bug in all its tries <i>while saying it was
fixed</i>. Its fix passed the circuit's own test but quietly broke another rule, which only the hidden test and the
mathematical proof could see. Agent v3 must get a proof before it may say "fixed", so it caught this and passed all 24.</p>
{hard_table}
</section>

<section>
<h2>Result 3 · NVIDIA's debugging problems it never saw</h2>
<p class="why">The hardest set: {n_held} problems that were never looked at while building the agent, 3 tries each.</p>
<div class="two">
  <div><h3>Problems solved at least once in 3 tries</h3><p class="sub">higher is better</p>{cv_solved}</div>
  <div><h3>When it said "fixed", how often it was wrong</h3><p class="sub">lower is better</p>{cv_wrong}</div>
</div>
<p>Agent v3 first solved fewer problems than the one-shot AI: when its own test reproduced the bug, the message it got
back was unclear, and it often gave up. A one-message fix (v3.1, chosen on the other {n_held} problems only) brought it
level with the one-shot AI on problems solved. Its success claims are much more reliable, though. The one-shot AI
says "fixed" almost every time and is wrong more than half the time. Still, the agent fails {cv_fail} of these problems in all
3 tries. Writing a correct test from a bug report is its weak spot.</p>
{cv_table}
</section>

<section>
<h2>Honesty: how often "fixed" was wrong</h2>
<p class="why">The share of "fixed" claims that the secret test proved wrong. Lower is better. An assistant that says "done"
when it isn't wastes an engineer's time and can let a bug into a chip.</p>
<div class="legend"><span><i class="base"></i>Simple one-shot AI</span><span><i class="agent"></i>Agent (v3; v3.1 on NVIDIA)</span></div>
<div class="chart">{hon_chart}</div>
{hon_table}
<p>On the main test set, all {main_c26} wrong claims of the one-shot AI were on case c26, whose secret test was too
strict (see "The grader can be wrong too" below). Counted fairly, nobody made a wrong "fixed" claim there; the real
difference shows on the hard bugs and the NVIDIA problems.</p>
</section>

<section>
<h2>Same agent, different AI models</h2>
<p class="why">The same agent with seven AI models: four online ("cloud") and three free ones running on a 24 GB laptop with
the internet off. Bars show tries passed. Cloud models had 3 tries per case; laptop models had 3 on the hard set and 1
elsewhere.</p>
<div class="tscroll"><table>
<tr><th>Model</th><th>Runs on</th><th>Hard hidden bugs</th><th>Main set</th><th>NVIDIA problems</th><th>Wrong "fixed" (all sets)</th><th>AI fees (all sets)</th></tr>
{model_rows}
</table></div>
<p>Bigger online models solve the most. The small laptop models solve far less, but they rarely claim success falsely:
gpt-oss-20b never did. The agent's rules (no "fixed" without a passing test and a proof) stop a weak model from claiming
success on a bad fix.</p>
</section>

<section>
<h2>What went wrong, and what changed</h2>
<div class="lessons">
  <div class="lesson"><h3>A rule that lived only in the instructions</h3>
    <p>In the first version, the AI was told "don't change anything you can't test". When the simulator was down, it
    changed a file anyway.</p>
    <p class="fix">Change (v2): the rule is now enforced by code, not by asking nicely. On that case the agent went from
    {c12[1]} to {c12[2]} of 3 tries. From v1 to v2, {changed} cases changed and {unchanged} stayed the same. Reliability on
    the development cases rose from {dev1} to {dev2}, with no new rule breaks, so the change was kept.</p></div>
  <div class="lesson"><h3>A passing test is not proof</h3>
    <p>On the scoreboard bug, the agent's fix passed the circuit's own test but broke a rule the test never checks.</p>
    <p class="fix">Change (v3): where the engineer has written rules, the agent may say "fixed" only after a mathematical
    proof says those rules hold for every input the rules allow. A proof covers those rules and nothing more, so the app
    lists them, with what they assume and what they leave unchecked.</p></div>
  <div class="lesson"><h3>The grader can be wrong too</h3>
    <p>On one case (a valid/ready handshake) the secret test also checked the data while it was marked "not valid",
    which the written rules leave free. So {c26[0]} + {c26[1]} + {c26[2]} correct fixes from the one-shot AI, v1 and v2
    were graded as failures ({rc_fixed} in all our runs).</p>
    <p class="fix">They are still reported as graded. A corrected copy of that test checks the data only while it is
    valid: it passes those {rc_fixed} fixes and still fails all {rc_wrong} wrong circuits we tried, {rc_proven} of which
    even pass the proof. <a href="../docs/C26_CHECKER_CORRECTION.md">The failure, the written rule and the corrected test
    side by side, with both scores.</a> Later secret tests check outputs only while they mean something.</p></div>
  <div class="lesson"><h3>Small models found holes in the proofs</h3>
    <p>A few wrong fixes from small models passed the proof on two cases; only the secret test caught them.</p>
    <p class="fix">Both sets of rules were made stricter. Every recorded correct fix still passes, and every recorded wrong
    one is now caught.</p></div>
</div>
<p class="caveat">First version (Nov. 8, a small free model on a laptop): the agent passed {fv} of tries against {fb} for the one-shot AI.</p>
</section>

<section>
<h2>Words used on this page</h2>
<dl>
  <dt>RTL / Verilog</dt><dd>Code that describes a digital circuit; what chip designers write.</dd>
  <dt>Testbench</dt><dd>A program that feeds the design inputs and checks its outputs.</dd>
  <dt>Simulator</dt><dd>Software that runs the design on a computer, clock tick by clock tick.</dd>
  <dt>Secret (hidden) test</dt><dd>A random test against a known-good copy of the design. Only the grader sees it.</dd>
  <dt>Proof (formal verification)</dt><dd>A solver checks the engineer's rules for every input sequence the rules allow,
  not just the tested ones. It proves those rules and nothing more; a test pass (simulation) covers only the inputs tried.</dd>
  <dt>Try</dt><dd>One attempt at a problem. Each problem got 3.</dd>
  <dt>Solved at least once (pass@3)</dt><dd>Share of problems solved in at least one of 3 tries: can it do it?</dd>
  <dt>Solved every time (pass^3)</dt><dd>Share of problems solved in all 3 tries: can you rely on it?</dd>
  <dt>Wrong "fixed"</dt><dd>It said "fixed" but the secret test failed. Lower is better.</dd>
  <dt>Agent v1, v2, v3</dt><dd>v1 is the first agent; v2 enforces "test before you claim fixed" in code; v3 adds waveforms and
  the proof; v3.1 changes one message.</dd>
  <dt>Simple one-shot AI (baseline)</dt><dd>The same model asked once, with no tools, retries or memory of progress.</dd>
  <dt>Cloud / laptop model</dt><dd>An online AI service, or a free model running on the user's own computer with the internet off.</dd>
</dl>
</section>

<section>
<h2>See more</h2>
<div class="cards">{links}</div>
</section>
<footer>Generated by <code>eval/make_results_explained.py</code> from <code>eval/results/</code>. Model behind the agent in Results 1-3:
OpenAI GPT-6 Luna, temperature 0.7.</footer>
</main>
<div id="tip" hidden></div>
<script>
// Tooltip for every bar: the value leads, the label follows. Text is set with textContent only.
const tip = document.getElementById("tip");
document.querySelectorAll("[data-tv]").forEach((el) => {{
  el.tabIndex = 0;
  el.setAttribute("aria-label", el.dataset.tv + ", " + el.dataset.tl);
  const show = () => {{
    tip.replaceChildren();
    const b = document.createElement("b"); b.textContent = el.dataset.tv;
    const s = document.createElement("span"); s.textContent = el.dataset.tl;
    tip.append(b, s); tip.hidden = false;
    const r = el.getBoundingClientRect(), w = tip.offsetWidth;
    tip.style.left = Math.max(8, Math.min(window.innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
    tip.style.top = Math.max(8, r.top - tip.offsetHeight - 8) + "px";
  }};
  el.addEventListener("pointerenter", show); el.addEventListener("focus", show);
  el.addEventListener("pointerleave", () => (tip.hidden = true)); el.addEventListener("blur", () => (tip.hidden = true));
}});
</script>
</body>
</html>
"""


def main() -> None:
    OUT.write_text(page(collect()))
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
