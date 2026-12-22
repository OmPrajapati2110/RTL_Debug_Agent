"""Tests for the December upgrade: escaped-bug cases, hidden-test masks, reproduce-first mode (CVDP), waveform
capture for the UI, and the UI's approval handshake and event stream. Offline, no API key."""
import json
import shutil
import sys
import threading
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cases"))

from rtl_agent import verify  # noqa: E402
from rtl_agent.agent import Agent, AgentConfig  # noqa: E402
from rtl_agent.llm import ScriptedModel  # noqa: E402
from rtl_agent.mcp_client import MCPToolClient  # noqa: E402
from rtl_agent.support import Memory, ScriptedApprover, ScriptedUser  # noqa: E402

CASE = ROOT / "cases" / "c01_bcd_counter"
BUGGY = (CASE / "workspace" / "rtl" / "bcd_counter.v").read_text()
FIXED = BUGGY.replace("if (q == 4'd10) q <= 4'd0;", "if (q == 4'd9) q <= 4'd0;")
REG_TB = """`timescale 1ns/1ps
module rt; reg clk = 0, rst = 1, en = 1; wire [3:0] q; wire carry; integer i;
bcd_counter d (.clk(clk), .rst(rst), .en(en), .q(q), .carry(carry)); always #5 clk = ~clk;
initial begin @(negedge clk); rst = 0; for (i = 0; i < 12; i = i + 1) @(negedge clk);
if (q !== 2) $display("TEST FAILED"); else $display("TEST PASSED"); $finish; end endmodule
"""


def call(tool, **args):
    return {"name": tool, "arguments": args}


@pytest.fixture
def notb(tmp_path):
    """c01 without its testbench or properties: only a bug report, as in a CVDP problem."""
    shutil.copytree(CASE / "workspace", tmp_path / "ws")
    for p in (tmp_path / "ws" / "tb").glob("*"):
        p.unlink()
    shutil.rmtree(tmp_path / "ws" / "formal", ignore_errors=True)
    return tmp_path / "ws"


def agent(tmp_path, script, **cfg):
    return Agent(ScriptedModel(script), ScriptedApprover("approve"), ScriptedUser(),
                 AgentConfig(runs_dir=str(tmp_path / "runs"), **cfg), memory=Memory(tmp_path / "mem.json"))


# ----------------------------------------------------------- cases
def test_escaped_bug_cases_are_registered_with_masks():
    import build_cases as B
    hard = [c for c in B.CASES if c["split"] == "hard"]
    assert len(hard) == 8 and all(c["tb_misses_bug"] and c["category"] == "escaped_bug" for c in hard)
    skid = next(c for c in hard if c["id"] == "d01_skid_buffer")
    tb = B.hidden_tb(skid)
    assert "((out_valid_ref) && (out_data_dut !== out_data_ref))" in tb   # data compared only while valid
    assert "(in_ready_dut !== in_ready_ref)" in tb                         # unmasked outputs unchanged


def test_unmasked_hidden_tb_text_is_unchanged_for_old_cases():
    import build_cases as B
    c01 = next(c for c in B.CASES if c["id"] == "c01_bcd_counter")
    assert B.hidden_tb(c01) == (CASE / "hidden" / "hidden_tb.v").read_text()


def test_run_eval_all_means_the_40_main_cases():
    from eval.run_eval import load_cases
    ids = [t["id"] for _, t in load_cases("all", None)]
    assert len(ids) == 40 and not any(i.startswith("d0") for i in ids)
    assert len(load_cases("hard", None)) == 8


# ----------------------------------------------------------- reproduce-first (no testbench)
def test_reproduce_first_rejects_patch_before_a_failing_test(tmp_path, notb):
    script = [
        {"tool_calls": [call("propose_patch", path="rtl/bcd_counter.v", content=FIXED, reason="wrap at 9")]},
        {"tool_calls": [call("finish", status="blocked", summary="gave up")]},
    ]
    a = agent(tmp_path, script, variant="v3", reproduce_first=True)
    st = a.run("BCD counter wraps at 10", notb)
    assert not st.completed_actions
    assert "REJECTED: no testbench" in json.dumps(st.messages)


def test_reproduce_first_fix_verified_by_own_test(tmp_path, notb):
    script = [
        {"tool_calls": [call("add_regression_test", name="wrap", content=REG_TB)]},
        {"tool_calls": [call("propose_patch", path="rtl/bcd_counter.v", content=FIXED, reason="wrap at 9")]},
        {"tool_calls": [call("finish", status="fixed", summary="too early")]},   # refused: test not re-run
        {"tool_calls": [call("add_regression_test", name="wrap", content=REG_TB)]},
        {"tool_calls": [call("finish", status="fixed", summary="fixed and verified")]},
    ]
    a = agent(tmp_path, script, variant="v3", reproduce_first=True)
    st = a.run("BCD counter wraps at 10", notb)
    msgs = json.dumps(st.messages)
    assert "bug reproduced" in msgs                              # FAILED/FAILED before any change = reproduction
    assert "REJECTED: you cannot report 'fixed' yet" in msgs
    assert st.status == "fixed" and st.last_regression_pass_step >= st.last_write_step


def test_reproduce_first_is_off_by_default(tmp_path, notb):
    """c10/h12-style cases have no testbench on purpose: without the flag the old behaviour stays."""
    a = agent(tmp_path, [{"tool_calls": [call("finish", status="needs_info", summary="no spec")]}], variant="v3")
    st = a.run("make it right", notb)
    assert st.status == "needs_info"


def test_fixed_claim_without_any_write_says_the_design_is_unchanged(tmp_path):
    """Nemotron Nano 9B v2 pilot: a rejected patch, then 'fixed' 14 times. The refusal must say nothing was written."""
    shutil.copytree(CASE / "workspace", tmp_path / "ws")
    script = [
        {"tool_calls": [call("propose_patch", path="rtl/bcd_counter.v", content=FIXED, reason="wrap at 9")]},
        {"tool_calls": [call("run_simulation", testbench="tb/tb_bcd_counter.v")]},
        {"tool_calls": [call("finish", status="fixed", summary="patched and tested")]},
        {"tool_calls": [call("finish", status="blocked", summary="gave up")]},
    ]
    st = agent(tmp_path, script, variant="v2").run("BCD counter wraps at 10", tmp_path / "ws")
    msgs = json.dumps(st.messages)
    assert "REJECTED: nothing was written" in msgs
    assert "nothing has been written in this run, so the design is unchanged" in msgs
    assert not st.completed_actions and st.status == "blocked"


@pytest.mark.skipif(not verify.formal_available(), reason="sby/yosys/z3 not installed")
def test_properties_catch_the_fixes_that_escaped_them(tmp_path):
    """Wrong fixes the old d02/h06 properties PROVED (only the hidden test caught them) must now be FAILED."""
    d02 = (ROOT / "cases/d02_credit_flow/workspace/rtl/credit_tx.v").read_text()
    h06 = (ROOT / "cases/h06_rr_arbiter/workspace/rtl/rr_arb4.v").read_text()
    escaped = {
        # Qwen3.5 9B: credits + return - send, so a return when no credit is owed is no longer ignored
        "d02_credit_flow": ("credit_tx.v", d02.split("        else if (send)")[0] + "        else\n            credits <= "
                            "credits + (credit_return ? 4'd1 : 4'd0) - (send ? 4'd1 : 4'd0);\n    end\nendmodule\n"),
        # Nemotron 3 Nano 4B: round-robin order is right, but after reset requester 3 goes first instead of 0
        "h06_rr_arbiter": ("rr_arb4.v", h06.replace("else if (found) last <= gidx;",
                                                    "else if (found) last <= gidx + 2'd1;")),
    }
    assert "gidx + 2'd1" in escaped["h06_rr_arbiter"][1]
    for case_id, (name, text) in escaped.items():
        (tmp_path / name).write_text(text)
        props = next((ROOT / "cases" / case_id / "workspace" / "formal").glob("*.sv"))
        assert verify.formal([str(tmp_path / name)], props)["result"] == "FAILED", case_id


# ----------------------------------------------------------- waveforms for the UI
def test_wave_dir_keeps_simulation_and_counterexample_vcds(tmp_path):
    shutil.copytree(ROOT / "cases" / "d01_skid_buffer" / "workspace", tmp_path / "ws")
    env = {"RTL_WORKSPACE": str(tmp_path / "ws"), "RTL_APPROVAL_KEY": "k", "RTL_WAVE_DIR": str(tmp_path / "w")}
    with MCPToolClient(env) as t:
        assert json.loads(t.call("run_simulation", {"testbench": "tb/tb_skid_buffer.v"}))["result"] == "PASSED"
        if verify.formal_available():
            assert json.loads(t.call("run_formal", {}))["result"] == "FAILED"
    names = sorted(p.name for p in (tmp_path / "w").glob("*.vcd"))
    assert names[0] == "01_sim_tb_skid_buffer.vcd"
    if verify.formal_available():
        assert names[1].startswith("02_cex_")
        from rtl_agent.ui.waves import vcd_to_json
        j = vcd_to_json(tmp_path / "w" / names[1], "cex")
        assert j["markers"] and j["markers"][0]["label"] == "assertion fails"
        assert any(s["name"] == "f_parked" for s in j["signals"])


def test_hidden_vcd_marks_mismatches_on_the_buggy_design(tmp_path):
    from eval.grader import run_hidden
    from rtl_agent.ui.waves import vcd_to_json
    case = ROOT / "cases" / "d01_skid_buffer"
    ok, _ = run_hidden(case, case / "workspace", vcd=tmp_path / "hidden.vcd")
    assert not ok
    j = vcd_to_json(tmp_path / "hidden.vcd", "hidden")
    assert j["markers"][0]["label"] == "mismatch #1"
    assert {"out_data_dut", "out_data_ref"} <= {s["name"] for s in j["signals"]}


# ----------------------------------------------------------- UI backend
def test_ui_approval_waits_for_the_browser(tmp_path):
    from rtl_agent.ui.server import UIRun
    run = UIRun("t", "req", tmp_path, None, {})
    out = {}
    th = threading.Thread(target=lambda: out.update(r=run.approver("rtl/a.v", "diff", "why")))
    th.start()
    for _ in range(50):
        if run.pending:
            break
        time.sleep(0.02)
    assert run.pending["type"] == "approval" and th.is_alive()      # the agent is blocked
    run.answer = {"approve": False, "reason": "not now"}
    run.answered.set()
    th.join(2)
    assert out["r"] == (False, "not now")
    req = next(e for e in run.events if e["type"] == "approval_request")
    assert req["answered"]                                          # a reloaded page will not ask again


def test_ui_event_keeps_result_of_a_truncated_formal_trace():
    from rtl_agent.ui.server import UIRun, _ui_event
    run = UIRun("t", "req", Path("/nonexistent"), None, {})
    raw = '<tool_output source="run_formal:" trust="untrusted">\n{"ok": true, "result": "FAILED", ' \
          '"failed_assertions": [{"line": 17, "assertion": "assert (busy[pdst]);", "step": 2}], "counterexample": "  st'
    ev = _ui_event(run, {"event": "tool_call", "step": 4, "name": "run_formal", "ok": True, "args": {}, "result": raw})
    assert ev["result"] == "FAILED" and ev["assertion"] == "assert (busy[pdst]);"


def test_cvdp_env_paths_map_into_a_space_free_temp_dir():
    from eval.cvdp import _env_file
    env = _env_file("SIM = icarus\nVERILOG_SOURCES = /code/rtl/a.sv /code/rtl/b.sv\nPYTHONPATH = /src\n")
    assert env == {"SIM": "icarus", "VERILOG_SOURCES": "/code/rtl/a.sv /code/rtl/b.sv", "PYTHONPATH": "/src"}


# ----------------------------------------------------------- model comparison dashboard
def test_model_comparison_reads_a_results_folder():
    from eval.compare_models import RESULTS, row, wanted
    d = RESULTS / "hard_agent_v3.1_openai_gpt-6-luna_k3"
    assert wanted(d) and not wanted(RESULTS / "hard_agent_v1_openai_gpt-6-luna_k3")
    r = row(d)
    assert r["bench"] == "hard" and r["tries"] == 24 and r["k"] == 3 and r["where"] == "cloud"
    assert r["agent"] == "agent v3.1" and 0 <= r["wrong"] <= r["claimed"]


# ----------------------------------------------------------- local models: tool calls left in the text
def test_text_tool_calls_from_gpt_oss_and_qwen():
    from rtl_agent.llm import text_tool_calls
    names = {"finish", "read_file"}
    harmony = '<|channel|>final <|constrain|>finish<|message|>{"status":"fixed","summary":"ok"}'
    assert [(c["name"], c["arguments"]) for c in text_tool_calls(harmony, names)] == [("finish", {"status": "fixed", "summary": "ok"})]
    qwen = 'sure <tool_call>{"name": "read_file", "arguments": {"path": "rtl/a.v"}}</tool_call>'
    assert text_tool_calls(qwen, names)[0]["arguments"] == {"path": "rtl/a.v"}
    assert text_tool_calls("We ran the formal proof. **Final status:** fixed.", names) == []
    assert text_tool_calls('<|constrain|>rm_rf<|message|>{"x":1}', names) == []      # unknown tools are ignored


def test_ui_memory_count_and_clear(tmp_path, monkeypatch):
    """The app shows how many fix notes later live runs will see, and clears them (e.g. before a demo take)."""
    from starlette.testclient import TestClient
    from rtl_agent.ui.server import app
    monkeypatch.setenv("RTL_AGENT_MEMORY", str(tmp_path / "memory.json"))
    mem = Memory()
    mem.add("skid buffer drained live in_data instead of the parked beat", ["rtl/skid_buffer.v"], "r1")
    mem.add("BCD counter wrapped at 10 instead of 9", ["rtl/bcd_counter.v"], "r2")
    client = TestClient(app())
    assert client.get("/api/memory").json() == {"notes": 2}
    assert client.post("/api/memory").json() == {"notes": 0}
    assert Memory().load() == []


def test_ui_results_list_systems_in_build_order():
    """Baseline first and v3.1 after v3, not the alphabetical order of the result folders."""
    from starlette.testclient import TestClient
    from rtl_agent.ui.server import SYSTEM_ORDER, app
    groups = TestClient(app()).get("/api/results").json()["groups"]
    assert groups["hard"], "the DV hard tier results are in the repository"
    for rows in groups.values():
        ranks = [SYSTEM_ORDER.get(r["system"], len(SYSTEM_ORDER)) for r in rows]
        assert ranks == sorted(ranks)
    assert groups["hard"][0]["system"] == "baseline"
