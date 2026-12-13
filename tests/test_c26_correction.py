"""The c26 checker correction (docs/C26_CHECKER_CORRECTION.md) and the proof scope shown beside every proof result.
Offline, no API key."""
import difflib
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import c26_recheck as R  # noqa: E402
from rtl_agent import verify  # noqa: E402
from rtl_agent.props_info import describe  # noqa: E402

WRONG = sorted((R.OUT / "wrong").glob("*.v"))


def test_corrected_check_differs_from_the_original_only_by_the_data_mask():
    original, corrected = R.checks()   # also fails if the original no longer equals its generator's output
    assert original == (R.CASE / "hidden" / "hidden_tb.v").read_text()
    changed = [l for l in difflib.ndiff(original.splitlines(), corrected.splitlines()[3:]) if l[:2] in ("- ", "+ ")]
    assert len(changed) == 2 and "((out_valid_ref) && (out_data_dut !== out_data_ref))" in changed[1]
    assert corrected == (R.OUT / "hidden_tb_corrected.v").read_text()


def test_every_recorded_c26_design_is_rebuilt_from_its_trace():
    tries = R.recorded_tries()
    assert len(tries) == 3 * 8 + 3 + 1            # 8 cloud runs x 3 tries, 3 laptop models x 1, the pilot
    graded_fail = [t for t in tries if t["status"] == "fixed" and t["hidden_ok"] is False]
    assert len(graded_fail) == 9 and all(not t["other_reasons"] for t in graded_fail)


def test_corrected_check_passes_the_graded_failures_and_rejects_every_wrong_circuit(tmp_path):
    orig_tb, corr_tb = R.CASE / "hidden" / "hidden_tb.v", R.OUT / "hidden_tb_corrected.v"
    seen = set()
    for t in R.recorded_tries():
        if t["sha"] in seen:
            continue
        seen.add(t["sha"])
        f = tmp_path / f"{t['sha'][:12]}.v"
        f.write_text(t["text"])
        original, corrected = R.run_hidden(f, orig_tb)["ok"], R.run_hidden(f, corr_tb)["ok"]
        assert original == bool(t["hidden_ok"]), t["system"]          # the original check reproduces the grade
        assert corrected == (t["system"] != "Nemotron 3 Nano 4B"), t["system"]
    assert len(WRONG) == 4
    for f in [R.ORIGINAL_RTL, *WRONG]:
        r = R.run_hidden(f, corr_tb)
        assert not r["ok"] and r["mismatches"] > 0, f.name


def test_regraded_scores_are_the_ones_in_parentheses_in_table_ii():
    tries = R.recorded_tries()
    out = R.OUT / "recorded"
    ok = {(t["run"], t["trial"]): R.run_hidden(out / f"{t['sha'][:12]}.v", R.OUT / "hidden_tb_corrected.v")["ok"]
          for t in tries}
    rows = {r["system"]: r for r in R.scores(ROOT / "eval" / "results", ok)}
    tex = (ROOT / "report" / "main.tex").read_text()
    for system in ("Baseline (1 call)", "Agent v1", "Agent v2 (guard)"):
        m = re.search(re.escape(system) + r" & (\d+) \((\d+)\)", tex)
        assert (rows[system]["graded"]["passed"], rows[system]["revised"]["passed"]) == tuple(map(int, m.groups()))
        assert rows[system]["revised"]["wrong_fixed"] == 0
    assert rows["Agent v3 (proof)"]["graded"] == rows["Agent v3 (proof)"]["revised"]
    assert (rows["GPT-6 Luna"]["graded"]["passed"], rows["GPT-6 Luna"]["revised"]["passed"]) == (119, 120)


@pytest.mark.skipif(not verify.formal_available(), reason="sby/yosys/z3 not installed")
def test_the_c26_not_checked_notes_are_true():
    """The c26 properties prove two wrong circuits (what they leave unchecked) and fail the one that moves stalled data."""
    got = {f.stem: verify.formal([str(f)], R.PROPS)["result"] for f in WRONG}
    assert got == {"always_ready": "FAILED", "data_not_held": "FAILED", "half_rate": "PROVEN",
                   "no_pass_through": "PROVEN"}


def test_proof_scope_lists_assertions_assumptions_and_gaps():
    d01 = describe(ROOT / "cases/d01_skid_buffer/workspace/formal/skid_buffer_props.sv")
    assert d01["sequential"] and "k-induction" in d01["method"]
    assert [a["text"] for a in d01["assertions"]][-1] == "parked beat comes out next"
    assert d01["assertions"][-1]["when"] == "!prst && pmoves && pfull"
    assert [a["expr"] for a in d01["assumptions"]] == ["rst", "f_stall < 3'd6"]
    assert "more than 5 cycles" in d01["assumptions"][1]["text"]
    assert len(d01["not_checked"]) == 2
    mux = describe(ROOT / "cases/c02_mux4/workspace/formal/mux4_props.sv")
    assert not mux["sequential"] and not mux["assumptions"] and len(mux["assertions"]) == 4
    every = [describe(p) for p in (ROOT / "cases").glob("*/workspace/formal/*.sv")]
    assert all(d["assertions"] for d in every)            # the reader finds the assertions in every properties file


@pytest.mark.skipif(not verify.formal_available(), reason="sby/yosys/z3 not installed")
def test_a_proven_result_says_what_it_covers():
    """The agent and the app read PROVEN with its scope: how many assertions, under which assumptions, and the gaps."""
    r = verify.formal([str(R.OUT / "recorded" / "f86da15c0ead.v")], R.PROPS)
    assert r["result"] == "PROVEN"
    assert "the 3 assertion(s)" in r["output"] and "assume statement(s) allow" in r["output"]
    assert "not checked" in r["output"] and len(r["not_checked"]) == 3
    assert r["assumptions"] == ["the design starts in reset (reset may come again at any later cycle)"]
