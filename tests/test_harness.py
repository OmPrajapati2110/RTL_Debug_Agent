"""Local mode (the small-model harness). Offline, no key: models are scripted."""
import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rtl_agent.agent import TOOL_SCHEMAS, TOOLS_V3, Agent, AgentConfig  # noqa: E402
from rtl_agent.harness import (coerce_args, compact_messages, facts_note, phase_tools,  # noqa: E402
                               repair_tool_calls)
from rtl_agent.llm import ScriptedModel  # noqa: E402
from rtl_agent.support import Memory, RunState, ScriptedApprover, ScriptedUser  # noqa: E402

NAMES = [t["name"] for t in TOOLS_V3]
CASE = ROOT / "cases" / "c01_bcd_counter"
FIXED = (CASE / "workspace" / "rtl" / "bcd_counter.v").read_text() \
    .replace("if (q == 4'd10) q <= 4'd0;", "if (q == 4'd9) q <= 4'd0;")


@pytest.fixture
def ws(tmp_path):
    shutil.copytree(CASE / "workspace", tmp_path / "ws")
    return tmp_path / "ws"


@pytest.mark.parametrize("text,name,args", [
    ('{"name": "run_simulation", "arguments": {"testbench": "tb/x.v"}}', "run_simulation", {"testbench": "tb/x.v"}),
    ('I will call {"tool": "read_file", "args": {"path": "rtl/a.v"}} now', "read_file", {"path": "rtl/a.v"}),
    ('{"list_files": {}}', "list_files", {}),
    ('run_simulation({"testbench": "tb/x.v"})', "run_simulation", {"testbench": "tb/x.v"}),
    ('<tool_call>{"name": "lint_verilog", "arguments": "{}"}</tool_call>', "lint_verilog", {}),
    ('```json\n{"name": "finish", "arguments": {"status": "fixed", "summary": "ok"}}\n```', "finish",
     {"status": "fixed", "summary": "ok"}),
    ("list_files()", "list_files", {}),
])
def test_repair_reads_common_text_shapes(text, name, args):
    calls = repair_tool_calls(text, NAMES)
    assert len(calls) == 1 and calls[0]["name"] == name and calls[0]["arguments"] == args
    assert calls[0]["id"].startswith("rep_")


def test_repair_ignores_plain_text_and_unknown_tools():
    assert repair_tool_calls("I think the bug is in the counter.", NAMES) == []
    assert repair_tool_calls('{"name": "delete_everything", "arguments": {}}', NAMES) == []


def test_coerce_fixes_form_not_meaning(ws):
    args, notes = coerce_args("run_simulation", {"tb": "tb_bcd_counter.v", "extra": 1},
                              TOOL_SCHEMAS["run_simulation"], ws)
    assert args == {"testbench": "tb/tb_bcd_counter.v"} and len(notes) == 3
    args, notes = coerce_args("finish", {"status": "Done", "summary": "ok"}, TOOL_SCHEMAS["finish"], ws)
    assert args["status"] == "fixed" and notes
    args, _ = coerce_args("read_file", {"path": "bcd_counter.v", "max_lines": "50"}, TOOL_SCHEMAS["read_file"], ws)
    assert args == {"path": "rtl/bcd_counter.v", "max_lines": 50}
    # a status that is not a known alias is left alone; validation then rejects it as usual
    args, _ = coerce_args("finish", {"status": "maybe", "summary": "x"}, TOOL_SCHEMAS["finish"], ws)
    assert args["status"] == "maybe"


def test_compaction_shortens_old_outputs_without_touching_the_record():
    msgs = [{"role": "user", "content": "fix it"}]
    for i in range(6):
        msgs.append({"role": "assistant", "content": "", "tool_calls": [
            {"id": f"c{i}", "name": "propose_patch", "arguments": {"path": "rtl/a.v", "content": "x" * 900, "reason": "r"}}]})
        msgs.append({"role": "tool", "tool_call_id": f"c{i}", "name": "read_file", "content": "y" * 2000})
    before = json.dumps(msgs)
    out = compact_messages(msgs, keep_last=2, max_old_chars=400)
    assert json.dumps(msgs) == before                       # the saved history is unchanged
    assert len(out) == len(msgs)                            # nothing removed, pairs stay intact
    assert len(out[2]["content"]) < 500 and len(out[-1]["content"]) == 2000
    assert "characters" in out[1]["tool_calls"][0]["arguments"]["content"]
    assert out[-2]["tool_calls"][0]["arguments"]["content"] == "x" * 900  # latest call kept whole


def test_phase_tools_and_facts():
    st = RunState.new("r", "/tmp", "v3")
    early = {t["name"] for t in phase_tools(TOOLS_V3, st)}
    assert "propose_patch" not in early and "run_formal" not in early and "run_simulation" in early
    st.sim_runs_ok = 1
    assert len(phase_tools(TOOLS_V3, st)) == len(TOOLS_V3)
    st.last_write_step = 3
    assert "not yet re-simulated" in facts_note(st)


def test_small_model_that_writes_tool_calls_as_text_still_fixes_the_bug(ws, tmp_path):
    """A small model that never uses real tool calls, misnames arguments and says 'done' instead of 'fixed'."""
    script = [
        {"text": 'list_files()'},
        {"text": '{"name": "run_simulation", "arguments": {"tb": "tb_bcd_counter.v"}}'},
        {"text": json.dumps({"tool": "propose_patch", "args": {"file": "rtl/bcd_counter.v", "content": FIXED,
                                                                "reason": "wrap at 9, not 10"}})},
        {"text": '```json\n{"name": "run_simulation", "arguments": {"testbench": "tb/tb_bcd_counter.v"}}\n```'},
        {"text": '{"finish": {"status": "done", "summary": "BCD counter now wraps at 9; test passes"}}'},
    ]
    a = Agent(ScriptedModel(script), ScriptedApprover("approve"), ScriptedUser(),
              AgentConfig(runs_dir=str(tmp_path / "runs"), variant="v2", harness="small"),
              memory=Memory(tmp_path / "m.json"))
    st = a.run("The BCD counter test fails. Fix it.", ws)
    assert st.status == "fixed", st.summary
    assert "4'd9" in (ws / "rtl/bcd_counter.v").read_text()
    events = [json.loads(l) for l in (tmp_path / "runs" / st.run_id / "trace.jsonl").read_text().splitlines()]
    assert sum(e["event"] == "harness_repair" for e in events) >= 5


def test_standard_harness_does_not_repair(ws, tmp_path):
    a = Agent(ScriptedModel([{"text": "list_files()"}] * 3), ScriptedApprover("approve"), ScriptedUser(),
              AgentConfig(runs_dir=str(tmp_path / "runs"), variant="v2"), memory=Memory(tmp_path / "m.json"))
    st = a.run("fix", ws)
    assert st.status == "blocked"  # three replies without a tool call: the standard loop gives up as before
