"""Checks the OpenAI/Anthropic adapters build valid requests and parse replies, using fake clients (offline)."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rtl_agent.agent import TOOLS  # noqa: E402
from rtl_agent.llm import AnthropicModel, OpenAIModel  # noqa: E402

HISTORY = [
    {"role": "user", "content": "Request: fix it"},
    {"role": "assistant", "content": "", "tool_calls": [{"id": "t1", "name": "list_files", "arguments": {}}]},
    {"role": "tool", "tool_call_id": "t1", "name": "list_files", "content": "[]"},
    {"role": "user", "content": "(resumed)"},
]


def test_openai_adapter():
    seen = {}

    def create(**kw):
        seen.update(kw)
        tc = NS(id="c9", function=NS(name="read_file", arguments='{"path": "rtl/a.v"}'))
        return NS(choices=[NS(message=NS(content=None, tool_calls=[tc]), finish_reason="tool_calls")],
                  usage=NS(prompt_tokens=1000, completion_tokens=100))

    m = OpenAIModel.__new__(OpenAIModel)
    m.client = NS(chat=NS(completions=NS(create=create)))
    m.model, m.temperature, m.seed = "gpt-4o-mini", 0.2, None
    r = m.complete("sys", HISTORY, TOOLS)
    assert r.tool_calls == [{"id": "c9", "name": "read_file", "arguments": {"path": "rtl/a.v"}}]
    assert abs(r.cost_usd - (1000 * 0.15 + 100 * 0.60) / 1e6) < 1e-12
    roles = [x["role"] for x in seen["messages"]]
    assert roles == ["system", "user", "assistant", "tool", "user"]
    assert seen["messages"][2]["tool_calls"][0]["function"]["name"] == "list_files"
    assert seen["tools"][0]["type"] == "function"


def test_anthropic_adapter():
    seen = {}

    def create(**kw):
        seen.update(kw)
        return NS(content=[NS(type="text", text="looking"), NS(type="tool_use", id="u1", name="lint_verilog", input={})],
                  usage=NS(input_tokens=500, output_tokens=40), stop_reason="tool_use")

    m = AnthropicModel.__new__(AnthropicModel)
    m.client = NS(messages=NS(create=create))
    m.model, m.temperature = "claude-haiku-5-5", 0.2
    r = m.complete("sys", HISTORY, TOOLS)
    assert r.text == "looking" and r.tool_calls[0]["name"] == "lint_verilog"
    roles = [x["role"] for x in seen["messages"]]
    assert roles == ["user", "assistant", "user"]  # tool result + resume note merged into one user turn
    assert seen["messages"][2]["content"][0]["type"] == "tool_result"
    assert seen["tools"][0]["input_schema"]["type"] == "object"


def test_reasoning_model_runs_with_reasoning_off():
    seen = {}

    def create(**kw):
        seen.update(kw)
        return NS(choices=[NS(message=NS(content="ok", tool_calls=None), finish_reason="stop")],
                  usage=NS(prompt_tokens=10, completion_tokens=2))

    m = OpenAIModel.__new__(OpenAIModel)
    m.client = NS(chat=NS(completions=NS(create=create)))
    m.model, m.temperature, m.seed = "gpt-6-luna", 0.7, None
    m.complete("sys", [{"role": "user", "content": "hi"}], [])
    assert seen["reasoning_effort"] == "none" and seen["temperature"] == 0.7
