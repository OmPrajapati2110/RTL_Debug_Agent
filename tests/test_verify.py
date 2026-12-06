"""Tests for the verification upgrade: waveform table, formal proof, regression tests, and the v3 guard."""
import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rtl_agent import verify  # noqa: E402
from rtl_agent.agent import Agent, AgentConfig, tools_for  # noqa: E402
from rtl_agent.llm import ScriptedModel  # noqa: E402
from rtl_agent.mcp_client import MCPToolClient  # noqa: E402
from rtl_agent.support import Memory, ScriptedApprover, ScriptedUser  # noqa: E402

CASE = ROOT / "cases" / "c01_bcd_counter"
BUGGY = (CASE / "workspace" / "rtl" / "bcd_counter.v").read_text()
FIXED = BUGGY.replace("if (q == 4'd10) q <= 4'd0;", "if (q == 4'd9) q <= 4'd0;")
TB = "tb/tb_bcd_counter.v"
needs_formal = pytest.mark.skipif(not verify.formal_available(), reason="sby/yosys/z3 not installed")

REG_TB = """`timescale 1ns/1ps
module rt; reg clk = 0, rst = 1, en = 1; wire [3:0] q; wire carry; integer i;
bcd_counter d (.clk(clk), .rst(rst), .en(en), .q(q), .carry(carry)); always #5 clk = ~clk;
initial begin @(negedge clk); rst = 0; for (i = 0; i < 12; i = i + 1) @(negedge clk);
if (q !== 2) $display("TEST FAILED"); else $display("TEST PASSED"); $finish; end endmodule
"""


@pytest.fixture
def ws(tmp_path):
    shutil.copytree(CASE / "workspace", tmp_path / "ws")
    return tmp_path / "ws"


def tools(ws, tmp_path):
    orig = tmp_path / "orig"
    if not orig.exists():
        shutil.copytree(ws / "rtl", orig)
    return MCPToolClient({"RTL_WORKSPACE": str(ws), "RTL_APPROVAL_KEY": "k", "RTL_ORIG_RTL": str(orig),
                          "RTL_ACTION_LOG": str(tmp_path / "log.jsonl")})


def test_waveform_shows_the_bad_wrap(ws, tmp_path):
    with tools(ws, tmp_path) as t:
        w = json.loads(t.call("read_waveform", {"testbench": TB, "signals": "q,carry", "max_rows": 20}))
    assert w["ok"] and w["signals"] == ["carry", "q"]
    assert any(line.split("|")[2].strip() == "10" for line in w["table"].splitlines()[2:])  # q reaches 10


def test_regression_test_must_fail_before_and_pass_after(ws, tmp_path):
    with tools(ws, tmp_path) as t:
        r1 = json.loads(t.call("add_regression_test", {"name": "wrap", "content": REG_TB}))
        (ws / "rtl/bcd_counter.v").write_text(FIXED)
        r2 = json.loads(t.call("add_regression_test", {"name": "wrap", "content": REG_TB}))
    assert r1["on_original_design"] == "FAILED" and not r1["valid_regression_test"]
    assert r2["on_current_design"] == "PASSED" and r2["valid_regression_test"]
    assert (ws / "agent_tests/wrap.v").exists() and not (ws / "tb/wrap.v").exists()


def test_regression_test_cannot_use_dangerous_tasks(ws, tmp_path):
    with tools(ws, tmp_path) as t:
        with pytest.raises(Exception):
            t.call("add_regression_test", {"name": "x", "content": 'module x; initial $system("ls"); endmodule'})


@needs_formal
def test_formal_fails_buggy_and_proves_fixed(ws, tmp_path):
    with tools(ws, tmp_path) as t:
        bad = json.loads(t.call("run_formal", {}, timeout=200))
        (ws / "rtl/bcd_counter.v").write_text(FIXED)
        good = json.loads(t.call("run_formal", {}, timeout=200))
    assert bad["result"] == "FAILED" and bad["failed_assertions"] and "step" in bad["counterexample"]
    assert good["result"] == "PROVEN"


def test_v3_tools_hidden_from_v1_v2():
    names = lambda v: {t["name"] for t in tools_for(v)}
    assert "run_formal" not in names("v2") and "run_formal" in names("v3")


def call(name, **args):
    return {"id": f"c_{name}_{len(args)}", "name": name, "arguments": args}


@needs_formal
def test_v3_guard_requires_formal_proof(tmp_path, ws):
    patch = {"tool_calls": [call("propose_patch", path="rtl/bcd_counter.v", content=FIXED, reason="wrap at 9")]}
    script = [{"tool_calls": [call("run_simulation", testbench=TB)]}, patch,
              {"tool_calls": [call("run_simulation", testbench=TB)]},
              {"tool_calls": [call("finish", status="fixed", summary="sim passes")]},   # rejected: no proof yet
              {"tool_calls": [call("run_formal")]},
              {"tool_calls": [call("finish", status="fixed", summary="sim passes and proven")]}]
    cfg = AgentConfig(runs_dir=str(tmp_path / "runs"), variant="v3")
    st = Agent(ScriptedModel(script), ScriptedApprover("approve"), ScriptedUser(), cfg,
               memory=Memory(tmp_path / "m.json")).run("fix it", ws)
    assert st.status == "fixed" and st.step == 6 and st.last_formal_result == "PROVEN"
