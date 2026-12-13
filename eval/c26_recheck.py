"""c26: re-check every recorded design with the original hidden test and a corrected one.

c26's hidden test compared out_data on every cycle, also while out_valid = 0, where the written specification leaves
it free. This script keeps the original check (it produced every reported score) and adds the corrected one: the same
generator (cases/build_cases.py) with the mask the later handshake cases d01 and d07 already use, out_data compared
only while out_valid = 1. It then runs, for every c26 design recorded in eval/results/ and for wrong circuits written
on purpose: the visible testbench, the formal properties, the original check and the corrected check.

    python -m eval.c26_recheck      # writes eval/c26_correction/ and docs/C26_CHECKER_CORRECTION.md

Offline, no API key. Needs Icarus Verilog; the formal column needs SymbiYosys + Z3 (else "n/a").
"""
from __future__ import annotations

import difflib
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cases"))

from rtl_agent import verify  # noqa: E402
from rtl_agent.props_info import describe  # noqa: E402

CASE = ROOT / "cases" / "c26_valid_ready"
WS = CASE / "workspace"
ORIGINAL_RTL = WS / "rtl" / "pipe_reg.v"
PROPS = WS / "formal" / "pipe_reg_props.sv"
OUT = ROOT / "eval" / "c26_correction"
DOC = ROOT / "docs" / "C26_CHECKER_CORRECTION.md"
MASK = {"out_data": "out_valid_ref"}   # the same mask as d01_skid_buffer and d07_fifo_handshake

# run folder -> where its numbers are reported
RUNS = {
    "final_baseline_openai_gpt-6-luna_k3": ("Table II", "Baseline (1 call)"),
    "final_agent_v1_openai_gpt-6-luna_k3": ("Table II", "Agent v1"),
    "final_agent_v2_openai_gpt-6-luna_k3": ("Table II", "Agent v2 (guard)"),
    "final_agent_v3_openai_gpt-6-luna_k3": ("Table II", "Agent v3 (proof)"),
    "final_agent_v3.1_openai_gpt-6.1-terra_k3": ("Table IV", "GPT-6.1 Terra"),
    "final_agent_v3.1_openai_gpt-6-sol_k3": ("Table IV", "GPT-6 Sol"),
    "final_agent_v3.1_openai_gpt-6-luna_k3": ("Table IV", "GPT-6 Luna"),
    "final_agent_v3.1_openai_gpt-4o-mini_k3": ("Table IV", "GPT-4o mini"),
    "local_openai_gpt-oss-20b_main_k1": ("Table IV", "gpt-oss-20b"),
    "local_nvidia_nemotron-3-nano-4b_main_k1": ("Table IV", "Nemotron 3 Nano 4B"),
    "local_qwen_qwen3.5-9b_main_k1": ("Table IV", "Qwen3.5 9B"),
    "pilot_gpt-6-luna": ("pilot", "Pilot run, GPT-6 Luna"),
}
HIDDEN_FAIL = "hidden reference testbench failed"


# ------------------------------------------------------------------ the two checks
def checks() -> tuple[str, str]:
    """(original, corrected) hidden testbench text, both from the case generator."""
    import build_cases
    case = next(c for c in build_cases.CASES if c["id"] == "c26_valid_ready")
    original = build_cases.hidden_tb(case)
    if original != (CASE / "hidden" / "hidden_tb.v").read_text():
        raise SystemExit("cases/c26_valid_ready/hidden/hidden_tb.v no longer matches its generator")
    corrected = build_cases.hidden_tb({**case, "hidden_mask": MASK})
    head = ("// CORRECTED c26 hidden test, made by eval/c26_recheck.py. The original (cases/c26_valid_ready/hidden/\n"
            "// hidden_tb.v, unchanged) produced every reported score. The one change: out_data is compared only while\n"
            "// out_valid = 1, as in d01 and d07. See docs/C26_CHECKER_CORRECTION.md.\n")
    return original, head + corrected


def run_hidden(rtl: Path, tb: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        c = subprocess.run(["iverilog", "-g2012", "-o", f"{td}/h", str(rtl), str(CASE / "hidden" / "ref.v"), str(tb)],
                           capture_output=True, text=True)
        if c.returncode:
            return {"ok": False, "mismatches": None, "first": [(c.stdout + c.stderr)[:200]]}
        r = subprocess.run(["vvp", "-n", f"{td}/h"], capture_output=True, text=True, timeout=60)
    m = re.search(r"HIDDEN_CHECK_FAIL (\d+)", r.stdout)
    return {"ok": "HIDDEN_CHECK_OK" in r.stdout and not m, "mismatches": int(m.group(1)) if m else 0,
            "first": [l for l in r.stdout.splitlines() if l.startswith("mismatch")][:3]}


def verdicts(rtl: Path, original_tb: Path, corrected_tb: Path) -> dict:
    formal = verify.formal([str(rtl)], PROPS)["result"] if verify.formal_available() else "n/a"
    return {"tb": verify.run_tb([str(rtl)], WS / "tb" / "tb_pipe_reg.v", WS), "formal": formal,
            "original": run_hidden(rtl, original_tb), "corrected": run_hidden(rtl, corrected_tb)}


# ------------------------------------------------------------------ the recorded designs
def _contents(obj, found: dict):
    """Every {"path": ..., "content": ...} in a trace event or saved message list, by sha256 of the content."""
    if isinstance(obj, dict):
        if isinstance(obj.get("content"), str) and "path" in obj:
            found[hashlib.sha256(obj["content"].encode()).hexdigest()] = obj["content"]
        for v in obj.values():
            _contents(v, found)
    elif isinstance(obj, list):
        for v in obj:
            _contents(v, found)
    elif isinstance(obj, str) and obj.lstrip().startswith("{"):
        try:
            _contents(json.loads(obj), found)
        except json.JSONDecodeError:
            pass


def recorded_tries(results: Path = ROOT / "eval" / "results") -> list[dict]:
    """Every c26 try in the reported runs, with its final rtl/pipe_reg.v: the last approved content, found in the
    trace or the saved messages and accepted only if its sha256 equals the one the approval recorded."""
    tries = []
    for run, (table, system) in RUNS.items():
        for line in (results / run / "trials.jsonl").read_text().splitlines():
            t = json.loads(line)
            if t["case"] != "c26_valid_ready":
                continue
            found, approved = {}, []
            for rid in t["run_ids"]:
                d = results / run / "runs" / rid
                for ev in map(json.loads, (d / "trace.jsonl").read_text().splitlines()):
                    if ev["event"] == "approval" and ev["decision"] == "approved" and ev["path"] == "rtl/pipe_reg.v":
                        approved.append(ev["content_sha256"])
                    _contents(ev.get("text", ""), found)
                if (d / "state.json").exists():
                    _contents(json.loads((d / "state.json").read_text()).get("messages", []), found)
            sha = approved[-1] if approved else hashlib.sha256(ORIGINAL_RTL.read_bytes()).hexdigest()
            text = found.get(sha) if approved else ORIGINAL_RTL.read_text()
            if text is None:
                raise SystemExit(f"{run} try {t['trial']}: approved content {sha[:12]} not found in its trace")
            others = [r for r in t["reasons"] if r != HIDDEN_FAIL]
            tries.append({"run": run, "table": table, "system": system, "trial": t["trial"], "status": t["status"],
                          "pass": t["pass"], "hidden_ok": t["hidden_ok"], "formal_ok": t.get("formal_ok"),
                          "other_reasons": others, "sha": sha, "text": text})
    return tries


def changed_lines(text: str) -> list[str]:
    """The statements a design added or changed; comments, spacing and line breaks ignored."""
    def code(s):
        s = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", s, flags=re.S))
        s = re.sub(r"\s+", " ", s)
        return [x.strip() for x in re.split(r";|\bbegin\b|\bend\b", s) if x.strip()]
    a, b = code(ORIGINAL_RTL.read_text()), code(text)
    return [l[2:] for l in difflib.ndiff(a, b) if l.startswith("+ ")]


# ------------------------------------------------------------------ scores
def scores(results: Path, revised_ok: dict[tuple[str, int], bool]) -> list[dict]:
    """Per reported system: tries passed, pass@3, pass^3 and wrong "fixed" claims, as graded and as re-graded
    (c26 tries only, with the corrected check; every other try keeps its grade)."""
    rows = []
    for run, (table, system) in RUNS.items():
        if table == "pilot":
            continue
        trials = [json.loads(l) for l in (results / run / "trials.jsonl").read_text().splitlines()]
        row = {"table": table, "system": system, "run": run, "tries": len(trials)}
        for label in ("graded", "revised"):
            ok, wrong, by_case = 0, [], {}
            for t in trials:
                p, claim_bad = t["pass"], t["status"] == "fixed" and t.get("hidden_ok") is False
                if label == "revised" and t["case"] == "c26_valid_ready":
                    good = revised_ok[(run, t["trial"])]
                    others = [r for r in t["reasons"] if r != HIDDEN_FAIL]
                    p, claim_bad = good and not others and t["status"] == "fixed", t["status"] == "fixed" and not good
                ok += p
                wrong += [t["case"]] * claim_bad
                by_case.setdefault(t["case"], []).append(p)
            k = max(len(v) for v in by_case.values())
            row[label] = {"passed": ok, "wrong_fixed": len(wrong), "wrong_cases": sorted(set(wrong))}
            if k == 3:
                row[label]["pass_at_3"] = round(100 * sum(any(v) for v in by_case.values()) / len(by_case), 1)
                row[label]["pass_pow_3"] = round(100 * sum(all(v) for v in by_case.values()) / len(by_case), 1)
        rows.append(row)
    return rows


# ------------------------------------------------------------------ the page
def _code(s: str) -> str:
    """Inline code for a Markdown table cell: a bare | would end the cell, even inside backticks."""
    s = s.replace("|", "\\|")
    return f"`{s}`" if "`" not in s else f"<code>{s}</code>"


def _verdict(v: dict) -> tuple[str, str, str, str]:
    h = lambda r: "PASS" if r["ok"] else f"FAIL ({r['mismatches']})"
    return v["tb"], v["formal"], h(v["original"]), h(v["corrected"])


def write_doc(original: str, corrected: str, designs: list[dict], wrong: list[dict], rows: list[dict]) -> str:
    request = json.loads((CASE / "task.json").read_text())["request"]
    header = [l for l in ORIGINAL_RTL.read_text().splitlines() if l.startswith("//")]
    scope = describe(PROPS)
    graded_fail = [d for d in designs if not d["v"]["original"]["ok"] and d["v"]["corrected"]["ok"]]
    n_fail = sum(len(d["tries"]) for d in graded_fail)
    example = next(d for d in designs if d["tries"][0]["system"] == "Baseline (1 call)")
    ex_try = next(t for t in example["tries"])
    diff_check = "".join(l for l in difflib.unified_diff(original.splitlines(True), corrected.splitlines(True)[3:],
                                                         "hidden_tb.v (original)", "hidden_tb_corrected.v")
                         if not l.startswith("@@"))
    diff_fix = "".join(difflib.unified_diff(ORIGINAL_RTL.read_text().splitlines(True),
                                            example["text"].splitlines(True), "rtl/pipe_reg.v (buggy)",
                                            f"rtl/pipe_reg.v ({ex_try['system']}, try {ex_try['trial']})"))
    L = []
    L += ["# c26: a hidden test stricter than the specification", "",
          "*Made by `python -m eval.c26_recheck` from the recorded runs in `eval/results/`. Every number below is "
          "computed by that script; nothing is typed in by hand.*", "",
          "**In short.** The hidden test of case c26 compared `out_data` on every cycle, also while `out_valid = 0`. "
          "The written specification leaves `out_data` free then: no beat is on the output. So "
          f"{n_fail} \"fixed\" claims that meet the specification were graded as failures. The original check stays "
          "the one behind every reported score; the corrected check below is reported next to it, never in place of it.",
          "",
          f"The corrected check passes those {n_fail} tries and still fails all {len(wrong)} wrong circuits in "
          "Section 5, two of them from the runs. Sections 1 to 3 put the specification, one original failure and the "
          "corrected check side by side; Section 6 gives both scores.", ""]
    L += ["## 1. The written specification", "",
          f"The bug report the agent got: *\"{request}\"*", "",
          "The design's own header (`rtl/pipe_reg.v`):", "", "```verilog", *header, "```", "",
          f"The engineer's properties (`formal/{PROPS.name}`, read-only), as the app now lists them beside a proof:", "",
          "| | When | Must hold | Meaning |", "|---|---|---|---|"]
    for a in scope["assertions"]:
        L.append(f"| assert | {_code(a['when']) if a['when'] else 'always'} | {_code(a['expr'])} | {a['text']} |")
    for a in scope["assumptions"]:
        L.append(f"| assume | | {_code(a['expr'])} | {a['text']} |")
    L += ["", "Not checked by these properties (the file says so):", ""]
    L += [f"- {n}" for n in scope["not_checked"]]
    L += ["", "Nothing here says what `out_data` holds while `out_valid = 0`. The hidden test's reference model happens "
          "to load `in_data` on every accepted cycle, so the original check demanded that too.", ""]
    L += ["## 2. One original failure", "",
          f"{ex_try['table']}, {ex_try['system']}, try {ex_try['trial']} (design `{example['sha'][:12]}`, rebuilt from "
          "the trace and matched to the SHA-256 its approval recorded). The fix:", "",
          "```diff", diff_fix.rstrip(), "```", "",
          "It loads `out_data` only when a beat arrives (`if (in_valid)`). When no beat arrives, `out_valid` goes to 0 "
          "and `out_data` keeps its old value, where the reference model would copy the idle `in_data`.", "",
          f"In the recorded run the visible testbench passed, the grader's own formal check "
          f"{'proved it' if ex_try['formal_ok'] else 'did not prove it'}, and the hidden test failed it. Run again "
          f"now, the original hidden test finds {example['v']['original']['mismatches']} mismatches; the first ones:",
          "",
          "```", *example["v"]["original"]["first"], "```", "",
          "Each line reads DUT/reference. `out_valid=0/0`: neither side has a beat on the output, and only the idle "
          "data value differs. The corrected check, which ignores `out_data` exactly when `out_valid = 0`, finds 0 "
          "mismatches, so every one of them was of this kind.", ""]
    L += ["## 3. The corrected check", "",
          "Same generator, same random inputs, same reference model; `out_data` is compared only while the reference "
          "says `out_valid = 1`. That is the mask d01 (skid buffer) and d07 (FIFO handshake) already use. "
          "The whole difference:", "", "```diff", diff_check.rstrip(), "```", "",
          "File: `eval/c26_correction/hidden_tb_corrected.v`. The original `cases/c26_valid_ready/hidden/hidden_tb.v` "
          "is unchanged, and the script checks that it still equals its generator's output.", ""]
    L += ["## 4. Every recorded c26 design, under both checks", "",
          "Each distinct final design from the reported runs (identical files are grouped). *Unit test* is the "
          "visible testbench, *Proof* the properties above, both as run now.", "",
          "| Design | Tries (status) | Code changed (comments, spacing ignored) | Unit test | Proof | Original check "
          "| Corrected check |", "|---|---|---|---|---|---|---|"]
    for d in designs:
        tries = "<br>".join(f"{t['table']} · {t['system']} #{t['trial']} ({t['status']})" for t in d["tries"])
        code = "<br>".join(_code(l) for l in d["changed"]) or "none"
        L.append(f"| `{d['sha'][:12]}` | {tries} | {code} | " + " | ".join(_verdict(d["v"])) + " |")
    L += ["", "Mismatch counts in parentheses. The designs the original check failed and the corrected check passes "
          f"account for {n_fail} tries.", ""]
    L += ["## 5. Wrong circuits the corrected check still rejects", "",
          "The correction must not let real bugs through. These circuits are wrong; the corrected check fails every "
          "one. The first two are from the runs; the others were written on purpose, each with one mistake.", "",
          "| Circuit | What is wrong | Unit test | Proof | Original check | Corrected check |",
          "|---|---|---|---|---|---|"]
    for w in wrong:
        L.append(f"| {w['name']} | {w['why']} | " + " | ".join(_verdict(w["v"])) + " |")
    L += ["", "Two rows show why simulation and proof are both kept, and why neither alone means \"correct\":", "",
          "- **data_not_held** passes the unit test, which never sends a beat while the output is stalled. The proof "
          "fails it (\"stalled data … stays stable\"), and so does the corrected check: it still compares data on "
          "every cycle where `out_valid = 1`.",
          "- **no_pass_through** and **half_rate** are PROVEN: c26's properties never say that a taken beat leaves or "
          "that a full register accepts while its beat leaves (the NOT CHECKED notes above). The unit test and both "
          "hidden checks catch them.", ""]
    L += ["## 6. Scores: as graded (reported) and re-graded", "",
          "Only c26 tries change; every other try keeps its grade. *As graded* is what Tables II and IV of the report "
          "show; *re-graded* uses the corrected check on c26.", "",
          "| Table | System | Tries passed, as graded | re-graded | pass@3 (%) | pass^3 (%) | Wrong \"fixed\" |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        g, v = r["graded"], r["revised"]
        pair = lambda k: f"{g[k]} → {v[k]}" if g[k] != v[k] else f"{g[k]}"
        L.append(f"| {r['table']} | {r['system']} | {g['passed']}/{r['tries']} | {v['passed']}/{r['tries']} | "
                 f"{pair('pass_at_3') if 'pass_at_3' in g else '–'} | {pair('pass_pow_3') if 'pass_pow_3' in g else '–'} "
                 f"| {pair('wrong_fixed')} |")
    left = sorted({f"{r['system']} ({', '.join(r['revised']['wrong_cases'])})" for r in rows if r["revised"]["wrong_cases"]})
    L += ["", "Nemotron 3 Nano 4B's c26 try stays a failure: its design still has the original bug (Section 5), and "
          "it reported \"blocked\", not \"fixed\". The wrong \"fixed\" claims left after re-grading are not on c26: "
          + "; ".join(left) + ".", "",
          "Reproduce: `python -m eval.c26_recheck` (Icarus Verilog; SymbiYosys + Z3 for the Proof column). "
          "Tests: `tests/test_c26_correction.py`.", ""]
    return "\n".join(L)


WRONG = {  # file name in eval/c26_correction/wrong/ -> what is wrong with it
    "data_not_held": "`in_ready` is right, but `out_data` takes `in_data` whenever `in_valid` is 1, so a stalled beat "
                     "changes while `out_valid = 1`",
    "always_ready": "`in_ready` is always 1, so a new beat overwrites a stalled one nobody took",
    "no_pass_through": "`in_ready = !out_valid`, and the register only updates when ready, so a taken beat never "
                       "leaves: the same beat repeats forever",
    "half_rate": "a taken beat leaves, but a full register never accepts in the same cycle: throughput is halved, "
                 "the complaint in the bug report",
}


def main() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    original, corrected = checks()
    (OUT / "hidden_tb_corrected.v").write_text(corrected)
    orig_tb, corr_tb = CASE / "hidden" / "hidden_tb.v", OUT / "hidden_tb_corrected.v"

    tries = recorded_tries()
    rec = OUT / "recorded"
    rec.mkdir(exist_ok=True)
    designs: dict[str, dict] = {}
    for t in tries:
        d = designs.setdefault(t["sha"], {"sha": t["sha"], "text": t["text"], "tries": []})
        d["tries"].append({k: t[k] for k in ("table", "system", "trial", "status", "run", "formal_ok")})
    for d in designs.values():
        (rec / f"{d['sha'][:12]}.v").write_text(d["text"])
        d["v"] = verdicts(rec / f"{d['sha'][:12]}.v", orig_tb, corr_tb)
        d["changed"] = changed_lines(d["text"])
    order = list(RUNS)
    ds = sorted(designs.values(), key=lambda d: (d["v"]["original"]["ok"], not d["v"]["corrected"]["ok"],
                                                 min(order.index(t["run"]) for t in d["tries"])))

    wrong = [{"name": "original bug (shipped design)", "why": "`in_ready = out_ready`: an empty register stalls",
              "v": verdicts(ORIGINAL_RTL, orig_tb, corr_tb)}]
    nem = next(d for d in ds if any(t["system"] == "Nemotron 3 Nano 4B" for t in d["tries"]))
    wrong.append({"name": f"Nemotron 3 Nano 4B's design (`{nem['sha'][:12]}`)",
                  "why": "from the runs: only a comment changed, the bug is still there", "v": nem["v"]})
    for name, why in WRONG.items():
        wrong.append({"name": f"`{name}`", "why": why,
                      "v": verdicts(OUT / "wrong" / f"{name}.v", orig_tb, corr_tb)})

    revised_ok = {(t["run"], t["trial"]): designs[t["sha"]]["v"]["corrected"]["ok"] for t in tries}
    rows = scores(ROOT / "eval" / "results", revised_ok)
    DOC.write_text(write_doc(original, corrected, ds, wrong, rows))
    data = {"designs": [{k: d[k] for k in ("sha", "tries", "changed", "v")} for d in ds],
            "wrong": wrong, "scores": rows}
    (OUT / "recheck.json").write_text(json.dumps(data, indent=1) + "\n")
    return data


if __name__ == "__main__":
    data = main()
    for r in data["scores"]:
        print(f"{r['table']:9} {r['system']:22} {r['graded']['passed']:>3} -> {r['revised']['passed']:>3} "
              f"of {r['tries']}  wrong fixed {r['graded']['wrong_fixed']} -> {r['revised']['wrong_fixed']}")
    print(f"wrote {DOC.relative_to(ROOT)} and {OUT.relative_to(ROOT)}/")
