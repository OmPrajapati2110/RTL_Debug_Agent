"""LM Studio path, end to end over real HTTP against a fake local server (offline, SIMULATED model)."""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import fake_lmstudio  # noqa: E402
from rtl_agent.agent import Agent, AgentConfig  # noqa: E402
from rtl_agent.llm import make_model  # noqa: E402
from rtl_agent.support import Memory, ScriptedApprover, ScriptedUser  # noqa: E402


def test_agent_fixes_case_through_lmstudio_api(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    shutil.copytree(ROOT / "cases/c01_bcd_counter/workspace", ws)
    srv, url, requests = fake_lmstudio.start("c01_bcd_counter", ws)
    try:
        monkeypatch.setenv("LMSTUDIO_BASE_URL", url)
        monkeypatch.setenv("NO_PROXY", "127.0.0.1,localhost")
        monkeypatch.delenv("RTL_AGENT_MODEL", raising=False)
        model = make_model("lmstudio", temperature=0.7)
        assert model.model == "qwen3-8b-test"          # auto-detected from /v1/models
        st = Agent(model, ScriptedApprover("approve"), ScriptedUser(),
                   AgentConfig(runs_dir=str(tmp_path / "runs")), memory=Memory(tmp_path / "m.json")).run("fix it", ws)
        assert st.status == "fixed" and st.cost_usd == 0.0
        assert "q == 4'd9" in (ws / "rtl/bcd_counter.v").read_text()
        assert requests[0]["tools"] and requests[0]["model"] == "qwen3-8b-test"
        assert any(m["role"] == "tool" for m in requests[-1]["messages"])  # tool results sent back in OpenAI format
    finally:
        srv.shutdown()
