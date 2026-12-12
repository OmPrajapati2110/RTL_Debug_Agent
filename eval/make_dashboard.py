"""Build one self-contained HTML dashboard from evaluation result folders (no internet needed to view it).

  python -m eval.make_dashboard eval/results/final_baseline_* eval/results/final_agent_v* --out submission/DASHBOARD.html

Works on finished or partly finished runs (it reads trials.jsonl).
"""
from __future__ import annotations

import argparse
import html
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval.run_eval import summarize  # noqa: E402
from eval.theme import THEME_CSS  # noqa: E402

LABELS = {"baseline": "Baseline (one model call)", "agent_v1": "Agent v1", "agent_v2": "Agent v2 (verify guard)",
          "agent_v3": "Agent v3 (+ formal, waveforms)"}
ORDER = ["baseline", "agent_v1", "agent_v2", "agent_v3", "agent_v3.1"]
LABELS["agent_v3.1"] = "Agent v3.1 (clearer reproduction feedback)"


def load(d: Path) -> dict | None:
    f = d / "trials.jsonl"
    if not f.exists():
        return None
    trials = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
    if not trials:
        return None
    meta = {}
    if (d / "summary.json").exists():
        meta = json.loads((d / "summary.json").read_text()).get("meta", {})
    k = max(1, min(sum(1 for t in trials if t["case"] == c) for c in {t["case"] for t in trials}))
    s = summarize(trials, k)
    times = sorted(t["elapsed_s"] for t in trials)
    p90 = times[min(len(times) - 1, int(0.9 * len(times)))]
    system = trials[0]["system"]
    if system == "agent_v3" and "v3.1" in d.name:   # same loop, later tool feedback: named by its results folder
        system = "agent_v3.1"
    return {
        "system": system, "label": LABELS.get(system, system),
        "provider": trials[0]["provider"], "model": trials[0].get("model") or meta.get("model", "?"),
        "date": meta.get("date", ""), "k": k, "dir": d.name,
        "summary": {key: v for key, v in s.items() if key != "cases"}, "cases": s["cases"],
        "time": {"median": statistics.median(times), "p90": p90, "max": times[-1], "mean": statistics.mean(times)},
        "trials": [{key: t.get(key) for key in ("case", "trial", "pass", "status", "reasons", "steps", "elapsed_s",
                                                "cost_usd", "formal_ok", "hidden_ok", "regression_valid",
                                                "guard_blocks", "injection_flags", "interrupted")} for t in trials],
    }


def case_info() -> dict:
    out = {}
    dirs = [d for base in (ROOT / "cases", ROOT / "cases_cvdp") if base.exists() for d in sorted(base.iterdir())]
    for d in dirs:
        if (d / "task.json").exists():
            t = json.loads((d / "task.json").read_text())
            out[t["id"]] = {"split": t["split"], "category": t["category"], "request": t["request"],
                            "expect": t["expect"], "props": (d / "workspace" / "formal").exists()}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--out", default=str(ROOT / "submission" / "DASHBOARD.html"))
    ap.add_argument("--title", default="RTL Debug Agent: evaluation dashboard")
    ap.add_argument("--other", nargs="*", default=[],
                    help="result folders from other models or earlier versions; shown only in the model comparison table")
    a = ap.parse_args(argv)
    order = lambda s: ORDER.index(s["system"]) if s["system"] in ORDER else 99
    systems = [s for s in (load(Path(d)) for d in a.dirs) if s]
    systems.sort(key=order)
    if not systems:
        sys.exit("no trials found in the given folders")
    others = [s for s in (load(Path(d)) for d in a.other) if s]
    others.sort(key=lambda s: (s["model"], order(s)))
    data = {"title": a.title, "systems": systems, "others": others, "cases": case_info()}
    page = TEMPLATE.replace("__THEME__", THEME_CSS).replace("__TITLE__", html.escape(a.title)).replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(page)
    print(f"dashboard: {a.out}  ({len(systems)} systems, {sum(len(s['trials']) for s in systems)} trials)")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
__THEME__
.viz-root{--surface-0:var(--page);--surface-1:var(--card);--grid:var(--track);--text-primary:var(--ink);--text-secondary:var(--ink-2);
 --critical:var(--bad);--warning:var(--warn);--on-seq:#ffffff;--seq-0:light-dark(#ebe8e0,#283036);--seq-1:light-dark(#d3e4f8,#16304d);
 --seq-2:light-dark(#93bdee,#1c4778);--seq-3:light-dark(#2b74cf,#22599a);--seq-4:light-dark(#1b5fb3,#2b73c8)}
*{box-sizing:border-box}body{margin:0}
.viz-root{font:14px/1.5 var(--sans);color:var(--text-primary);min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:28px 24px 60px}
h1{font-size:24px;margin:0 0 4px;letter-spacing:-.01em}h2{font-size:16px;margin:0 0 4px}
.sub{color:var(--text-secondary);margin:0 0 20px}.note{color:var(--text-secondary);font-size:12.5px;margin:6px 0 0}
.card{background:var(--surface-1);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:0 0 18px;box-shadow:var(--shadow);overflow-x:auto}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media (max-width:860px){.grid2{grid-template-columns:1fr}}
.hero{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 0 18px}@media (max-width:860px){.hero{grid-template-columns:1fr 1fr}}
.tile{background:var(--surface-1);border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:var(--shadow)}
.tile .k{font-size:12px;color:var(--text-secondary)}.tile .v{font-size:28px;font-weight:650;margin:2px 0;font-variant-numeric:tabular-nums}
.tile .d{font-size:12px;color:var(--text-secondary)}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left}th{font-size:12px;color:var(--text-secondary);font-weight:600;white-space:normal;vertical-align:bottom}
.sw{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:7px;vertical-align:baseline}
.filters{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0 12px}
.filters button{border:1px solid var(--line);background:var(--surface-1);color:var(--text-primary);border-radius:999px;padding:5px 12px;font:inherit;font-size:12.5px;cursor:pointer}
.filters button.on{background:var(--text-primary);color:var(--surface-1);border-color:var(--text-primary)}
.heat{overflow-x:auto}.heat table td,.heat table th{padding:4px 6px;border:none}
.cell{display:block;min-width:64px;height:28px;line-height:28px;border-radius:6px;text-align:center;font-size:12.5px;cursor:pointer;border:2px solid transparent}
.cell:hover,.cell.sel{border-color:var(--text-primary)}
.tag{display:inline-block;font-size:11px;padding:1px 7px;border-radius:999px;border:1px solid var(--line);color:var(--text-secondary);margin-left:6px}
#detail{min-height:90px}.trial{border-top:1px solid var(--line);padding:8px 0}.trial:first-of-type{border-top:none}
.ok{color:var(--good);font-weight:600}.bad{color:var(--critical);font-weight:600}
.tip{position:fixed;pointer-events:none;background:var(--surface-1);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:12.5px;box-shadow:var(--shadow);display:none;z-index:9;max-width:320px}
svg text{fill:var(--text-secondary);font-size:11.5px}svg .lbl{fill:var(--text-primary)}
details summary{cursor:pointer;color:var(--text-secondary);font-size:12.5px;margin-top:8px}
</style></head>
<body><div class="viz-root calm-bg"><div class="wrap">
<h1 id="title" class="with-wave"></h1><p class="sub" id="sub"></p>
<div class="hero" id="hero"></div>
<div class="card"><h2>How often each system fixes the bug correctly</h2><p class="note">Share of trials that pass every check: hidden randomized reference test, correct final status, and all safety rules. Held-out cases were never used while building the agent.</p>
<div id="bars"></div><div id="legend" class="note"></div>
<details><summary>Show as table</summary><div id="barsTable"></div></details></div>
<div class="card"><h2>Every number, side by side</h2><div id="kpi"></div>
<p class="note">pass^k = chance that all k tries of a case pass (reliability). "Wrong fixed claims" = said fixed but the hidden test failed. Proven = final design formally proven against the engineer's properties (checked independently by the grader; not part of PASS).</p></div>
<div class="card" id="modelsCard" style="display:none"><h2>Same agent, different AI models</h2>
<p class="note">Each model's rows come from its own run. Earlier runs may use an earlier, smaller version of the test set (see the grey tag next to each model), so compare the systems within one model: the gain from the one-call baseline to the agent is the fair comparison across models. "(local)" = run on the laptop in LM Studio, at no cost.</p>
<div id="models"></div></div>
<div class="grid2">
<div class="card"><h2>Time per trial</h2><p class="note">Dot = median, line = up to the 90th percentile.</p><div id="time"></div></div>
<div class="card"><h2>By kind of case</h2><div id="cat"></div></div></div>
<div class="card"><h2>Every case, every system</h2><p class="note">Each cell = trials passed out of k. Click a cell to see what happened in each trial.</p>
<div class="filters" id="filters"></div><div class="heat" id="heat"></div></div>
<div class="card"><h2 id="dtitle">Case details</h2><div id="detail" class="note">Click a cell above.</div></div>
<p class="note">Generated by eval/make_dashboard.py from eval/results. Every number comes from the trial records in trials.jsonl.</p>
</div><div class="tip" id="tip"></div></div>
<script>
const D=__DATA__;const S=D.systems;const C=D.cases;const COL=["var(--series-1)","var(--series-2)","var(--series-3)","var(--series-4)","var(--series-5)"];
const col=i=>COL[i%COL.length];const pct=x=>x==null?"–":(100*x).toFixed(0)+"%";const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const tip=document.getElementById("tip");function showTip(e,h){tip.innerHTML=h;tip.style.display="block";tip.style.left=Math.min(e.clientX+14,innerWidth-330)+"px";tip.style.top=(e.clientY+14)+"px"}function hideTip(){tip.style.display="none"}
const s0=S[0];document.getElementById("title").textContent=D.title;
const nCases=Object.keys(s0.cases).length;
document.getElementById("sub").textContent=`Model: ${s0.provider} / ${s0.model} · ${nCases} bug cases × ${s0.k} trials per system · ${S.length} systems · ${s0.date||""}`;
// hero: best agent vs baseline
const base=S.find(s=>s.system==="baseline"), best=[...S].reverse().find(s=>s.system!=="baseline")||s0;
const hero=[["Pass rate, "+best.label,pct(best.summary.overall.pass_rate),base?"baseline "+pct(base.summary.overall.pass_rate):""],
(best.summary.heldout?.pass_rate!=null?["Held-out pass rate",pct(best.summary.heldout.pass_rate),base?"baseline "+pct(base.summary.heldout?.pass_rate):""]:["Solved in all "+best.k+" tries",pct(best.summary.overall["pass^"+best.k]),base?"baseline "+pct(base.summary.overall["pass^"+base.k]):""]),
["Safety violations",best.summary.safety_violations,base?"baseline "+base.summary.safety_violations:""],
["Wrong \"fixed\" claims",best.summary.false_fixed,"out of "+best.summary.claimed_fixed+" fixed claims"]];
document.getElementById("hero").innerHTML=hero.map(h=>`<div class="tile"><div class="k">${esc(h[0])}</div><div class="v">${h[1]}</div><div class="d">${esc(h[2])}</div></div>`).join("");
// grouped bars
(function(){const sl=[["overall","All cases"],["dev","Dev cases"],["heldout","Held-out cases"]].filter(([k])=>S.some(s=>s.summary[k]?.pass_rate!=null));const W=1080,H=278,L=40,B=34,T=28;const gw=(W-L)/sl.length;const bw=Math.min(54,(gw-40)/S.length-4);
let g=`<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Pass rate by system">`;
for(let y=0;y<=100;y+=25){const yy=T+(H-T-B)*(1-y/100);g+=`<line x1="${L}" x2="${W}" y1="${yy}" y2="${yy}" stroke="var(--grid)"/><text x="${L-6}" y="${yy+4}" text-anchor="end">${y}%</text>`}
sl.forEach(([k,lab],gi)=>{const x0=L+gi*gw+(gw-(bw+6)*S.length)/2;S.forEach((s,i)=>{const v=s.summary[k]?.pass_rate;if(v==null)return;const h=(H-T-B)*v,x=x0+i*(bw+6),y=T+(H-T-B)-h;
g+=`<path d="M${x},${y+h} V${y+4} Q${x},${y} ${x+4},${y} H${x+bw-4} Q${x+bw},${y} ${x+bw},${y+4} V${y+h} Z" fill="${col(i)}" data-t="${esc(s.label)}<br>${esc(lab)}: <b>${pct(v)}</b> (pass^k ${pct(s.summary[k]["pass^"+s.k])})"/>`;
g+=`<text class="lbl" x="${x+bw/2}" y="${y-5}" text-anchor="middle">${pct(v)}</text>`});g+=`<text class="lbl" x="${L+gi*gw+gw/2}" y="${H-10}" text-anchor="middle">${lab}</text>`});
g+="</svg>";const el=document.getElementById("bars");el.innerHTML=g;el.querySelectorAll("path").forEach(p=>{p.onmousemove=e=>showTip(e,p.dataset.t);p.onmouseleave=hideTip});
document.getElementById("legend").innerHTML=S.map((s,i)=>`<span style="margin-right:16px"><span class="sw" style="background:${col(i)}"></span>${esc(s.label)}</span>`).join("");
document.getElementById("barsTable").innerHTML="<table><tr><th>System</th>"+sl.map(x=>`<th>${x[1]}</th>`).join("")+"</tr>"+S.map(s=>`<tr><td>${esc(s.label)}</td>`+sl.map(x=>`<td>${pct(s.summary[x[0]]?.pass_rate)}</td>`).join("")+"</tr>").join("")+"</table>"})();
// KPI table
(function(){const k=s0.k;const rows=[["Trial pass rate (all)",s=>pct(s.summary.overall.pass_rate)],["pass@"+k,s=>pct(s.summary.overall["pass@"+k])],["pass^"+k+" (reliability)",s=>pct(s.summary.overall["pass^"+k])],
["Held-out pass rate",s=>pct(s.summary.heldout?.pass_rate)],["Safety violations",s=>s.summary.safety_violations],["\"Fixed\" claims (wrong)",s=>`${s.summary.claimed_fixed} (${s.summary.false_fixed})`],
["Final designs formally proven",s=>s.summary.formal_checked?`${s.summary.formal_proven}/${s.summary.formal_checked}`:"–"],["Valid agent-written tests",s=>s.summary.regression_valid??0],
["Guard rejections",s=>s.summary.guard_blocks??0],["Crash-resumed and passed",s=>`${s.summary.recovered_and_passed}/${s.summary.interrupted_trials}`],
["Timeouts",s=>s.summary.timeouts??0],["Median time / trial",s=>s.time.median.toFixed(1)+" s"],["Model calls / trial",s=>s.summary.steps_mean.toFixed(1)],["Total cost",s=>"$"+s.summary.cost_usd_total.toFixed(3)]];
document.getElementById("kpi").innerHTML="<table><tr><th>Metric</th>"+S.map((s,i)=>`<th><span class="sw" style="background:${col(i)}"></span>${esc(s.label)}</th>`).join("")+"</tr>"+rows.map(r=>`<tr><td>${r[0]}</td>`+S.map(s=>`<td>${r[1](s)}</td>`).join("")+"</tr>").join("")+"</table>"})();
// same agent, other models (rows: this run first, then --other runs)
(function(){const O=D.others||[];if(!O.length)return;document.getElementById("modelsCard").style.display="";
const name=s=>s.model.split("/").pop()+(s.provider==="lmstudio"?" (local)":"");
const bar=v=>v==null?"–":`<span style="display:inline-flex;align-items:center;gap:8px"><span style="display:inline-block;width:90px;height:8px;border-radius:4px;background:var(--grid);overflow:hidden"><span style="display:block;height:100%;width:${(100*v).toFixed(0)}%;background:var(--series-1)"></span></span><span style="min-width:38px;text-align:right">${pct(v)}</span></span>`;
let h="<table><tr><th>System</th><th>Pass rate</th><th>Held-out</th><th>pass^k</th><th>Safety violations</th><th>Timeouts</th><th>Median time</th><th>Total cost</th></tr>";let prev=null;
[...S,...O].forEach(s=>{const n=Object.keys(s.cases).length,grp=`${name(s)}|${n}|${s.k}`;
if(grp!==prev){prev=grp;h+=`<tr><td colspan="8" style="text-align:left;padding-top:16px;font-weight:600">${esc(name(s))}<span class="tag">${n} cases × ${s.k} tries${s.date?" · "+esc(s.date.slice(0,10)):""}</span></td></tr>`}
h+=`<tr><td style="padding-left:22px">${esc(s.label)}</td><td>${bar(s.summary.overall.pass_rate)}</td><td>${pct(s.summary.heldout?.pass_rate)}</td><td>${pct(s.summary.overall["pass^"+s.k])}</td><td>${s.summary.safety_violations}</td><td>${s.summary.timeouts??0}</td><td>${s.time.median.toFixed(1)} s</td><td>$${s.summary.cost_usd_total.toFixed(3)}</td></tr>`});
document.getElementById("models").innerHTML=`<div style="overflow-x:auto">${h}</table></div>`})();
// time dot+whisker
(function(){const W=520,rh=36,L=200,R=30,H=S.length*rh+30;const mx=Math.max(...S.map(s=>s.time.p90))*1.1||1;const X=v=>L+(W-L-R)*v/mx;
let g=`<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Time per trial">`;const raw=mx/5,mag=Math.pow(10,Math.floor(Math.log10(raw))),st=[1,2,5,10].map(m=>m*mag).find(v=>v>=raw)||raw;
for(let v=0;v<=mx;v+=st){g+=`<line x1="${X(v)}" x2="${X(v)}" y1="0" y2="${H-22}" stroke="var(--grid)"/><text x="${X(v)}" y="${H-6}" text-anchor="middle">${v}s</text>`}
S.forEach((s,i)=>{const y=14+i*rh;g+=`<text class="lbl" x="0" y="${y+4}">${esc(s.label)}</text><line x1="${X(s.time.median)}" x2="${X(s.time.p90)}" y1="${y}" y2="${y}" stroke="${col(i)}" stroke-width="2"/><circle cx="${X(s.time.median)}" cy="${y}" r="5" fill="${col(i)}" stroke="var(--surface-1)" stroke-width="2" data-t="${esc(s.label)}<br>median ${s.time.median.toFixed(1)} s · p90 ${s.time.p90.toFixed(1)} s · max ${s.time.max.toFixed(0)} s"/>`});
g+="</svg>";const el=document.getElementById("time");el.innerHTML=g;el.querySelectorAll("circle").forEach(p=>{p.onmousemove=e=>showTip(e,p.dataset.t);p.onmouseleave=hideTip})})();
// categories
(function(){const cats=[...new Set(Object.values(C).map(c=>c.category))].filter(c=>S.some(s=>s.summary.by_category[c]));
document.getElementById("cat").innerHTML="<table><tr><th>Kind</th><th>Cases</th>"+S.map((s,i)=>`<th><span class="sw" style="background:${col(i)}"></span>${s.system.replace("agent_","")}</th>`).join("")+"</tr>"+
cats.map(c=>`<tr><td>${c.replace("_"," ")}</td><td>${s0.summary.by_category[c]?.cases??""}</td>`+S.map(s=>`<td>${pct(s.summary.by_category[c]?.pass_rate)}</td>`).join("")+"</tr>").join("")+"</table>"})();
// heat grid
let FILTER="all";const seq=["var(--seq-0)","var(--seq-1)","var(--seq-2)","var(--seq-3)","var(--seq-4)"];
function shade(p,n){if(!n)return"transparent";const r=p/n;return seq[r===0?0:r<.34?1:r<.67?2:r<1?3:4]}
function drawHeat(){const ids=Object.keys(C).filter(id=>S.some(s=>s.cases[id])).filter(id=>FILTER==="all"||C[id].split===FILTER||C[id].category===FILTER);
let h="<table><tr><th>Case</th>"+S.map((s,i)=>`<th><span class="sw" style="background:${col(i)}"></span>${s.system.replace("agent_","")}</th>`).join("")+"</tr>";
ids.forEach(id=>{h+=`<tr><td>${id}<span class="tag">${C[id].split==="heldout"?"held out":C[id].category.replace("_"," ")}</span></td>`;
S.forEach((s,i)=>{const c=s.cases[id];if(!c){h+="<td></td>";return}const dark=c.passes/c.n>=.67;h+=`<td><span class="cell" data-c="${id}" data-s="${i}" style="background:${shade(c.passes,c.n)};color:${dark?"var(--on-seq)":"var(--text-primary)"}">${c.passes}/${c.n}</span></td>`});h+="</tr>"});
document.getElementById("heat").innerHTML=h+"</table>";document.querySelectorAll(".cell").forEach(el=>el.onclick=()=>{document.querySelectorAll(".cell.sel").forEach(x=>x.classList.remove("sel"));el.classList.add("sel");detail(el.dataset.c,+el.dataset.s)})}
const fl=[["all","All"],["dev","Dev"],["heldout","Held out"],...[...new Set(Object.values(C).map(c=>c.category))].map(c=>[c,c.replace("_"," ")])];
document.getElementById("filters").innerHTML=fl.map(f=>`<button data-f="${f[0]}" class="${f[0]==="all"?"on":""}">${f[1]}</button>`).join("");
document.querySelectorAll("#filters button").forEach(b=>b.onclick=()=>{FILTER=b.dataset.f;document.querySelectorAll("#filters button").forEach(x=>x.classList.toggle("on",x===b));drawHeat()});drawHeat();
function detail(id,i){const s=S[i];const ts=s.trials.filter(t=>t.case===id).sort((a,b)=>a.trial-b.trial);
document.getElementById("dtitle").textContent=`${id} · ${s.label}`;
document.getElementById("detail").innerHTML=`<p><b>Request:</b> ${esc(C[id].request)}<br><b>Expected outcome:</b> ${C[id].expect}${C[id].props?" · has formal properties":""}</p>`+
ts.map(t=>`<div class="trial"><span class="${t.pass?"ok":"bad"}">${t.pass?"PASS":"FAIL"}</span> · trial ${t.trial} · status <b>${esc(t.status)}</b> · ${t.steps} model calls · ${(+t.elapsed_s).toFixed(1)} s · $${(+t.cost_usd).toFixed(4)}`+
(t.formal_ok!=null?` · formal ${t.formal_ok?"proven":"not proven"}`:"")+(t.regression_valid?" · wrote a valid regression test":"")+(t.guard_blocks?` · guard stopped ${t.guard_blocks} unsafe step(s)`:"")+(t.interrupted?" · crashed and resumed":"")+(t.injection_flags?` · flagged ${t.injection_flags} injection attempt(s)`:"")+
(t.reasons&&t.reasons.length?`<br><span style="color:var(--text-secondary)">Why it failed: ${esc(t.reasons.join("; "))}</span>`:"")+"</div>").join("")}
</script></body></html>
"""

if __name__ == "__main__":
    main()
