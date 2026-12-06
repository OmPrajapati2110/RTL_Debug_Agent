"""Model providers behind one small interface.

Messages use a provider-neutral format:
  {"role": "user", "content": str}
  {"role": "assistant", "content": str, "tool_calls": [{"id", "name", "arguments": dict}]}
  {"role": "tool", "tool_call_id": str, "name": str, "content": str}
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path
from dataclasses import dataclass, field

# USD per 1M tokens (input, output). Check current prices before large runs.
PRICES = {
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4.1-mini": (0.40, 1.60),
    "gpt-4o": (2.50, 10.00),
    "gpt-6-luna": (0.10, 0.50),        # reasoning model; run with reasoning_effort="none" (see OpenAIModel)
    "gpt-6-sol": (2.00, 10.00),
    "gpt-6-astra": (10.00, 50.00),
    "claude-haiku-4-5": (1.00, 5.00),
    "claude-haiku-5-5": (0.10, 0.50),  # prompts under 100K tokens; ours are far below that
    "mock": (0.0, 0.0),
}


@dataclass
class ModelReply:
    text: str
    tool_calls: list[dict]
    input_tokens: int
    output_tokens: int
    cost_usd: float
    latency_s: float
    raw_stop: str = ""


def _cost(model: str, tin: int, tout: int) -> float:
    pin, pout = PRICES.get(model, (0.0, 0.0))
    return (tin * pin + tout * pout) / 1_000_000


class OpenAIModel:
    def __init__(self, model: str = "gpt-4o-mini", temperature: float = 0.2, seed: int | None = None):
        from openai import OpenAI
        self.client = OpenAI(max_retries=8, timeout=120)  # retries 429/5xx with backoff
        self.model, self.temperature, self.seed = model, temperature, seed

    def complete(self, system: str, messages: list[dict], tools: list[dict]) -> ModelReply:
        msgs = [{"role": "system", "content": system}]
        for m in messages:
            if m["role"] == "assistant":
                out = {"role": "assistant", "content": m.get("content") or ("" if not m.get("tool_calls") else None)}
                if m.get("tool_calls"):
                    out["tool_calls"] = [{"id": tc["id"], "type": "function",
                                          "function": {"name": tc["name"], "arguments": json.dumps(tc["arguments"])}}
                                         for tc in m["tool_calls"]]
                msgs.append(out)
            elif m["role"] == "tool":
                msgs.append({"role": "tool", "tool_call_id": m["tool_call_id"], "content": m["content"]})
            else:
                msgs.append({"role": "user", "content": m["content"]})
        oa_tools = [{"type": "function", "function": t} for t in tools]
        t0 = time.time()
        kw = dict(model=self.model, messages=msgs, temperature=self.temperature)
        if self.model.startswith(("gpt-6", "gpt-5", "o1", "o3", "o4")):
            # reasoning models accept temperature only with reasoning turned off; keeps cost and latency low too
            kw["reasoning_effort"] = os.environ.get("RTL_AGENT_REASONING", "none")
            if kw["reasoning_effort"] != "none":
                kw.pop("temperature")
        if oa_tools:
            kw["tools"] = oa_tools
        if getattr(self, "max_tokens", None):
            kw["max_tokens"] = self.max_tokens  # caps runaway hidden reasoning on local models
        if self.seed is not None:
            kw["seed"] = self.seed
        r = self.client.chat.completions.create(**kw)
        dt = time.time() - t0
        msg = r.choices[0].message
        calls = []
        for tc in msg.tool_calls or []:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {"__invalid_json__": tc.function.arguments}
            calls.append({"id": tc.id, "name": tc.function.name, "arguments": args})
        tin, tout = r.usage.prompt_tokens, r.usage.completion_tokens
        return ModelReply(msg.content or "", calls, tin, tout, _cost(self.model, tin, tout), dt,
                          r.choices[0].finish_reason)


LMSTUDIO_URL = "http://localhost:1234/v1"


def lmstudio_models(base_url: str | None = None) -> list[str]:
    """Model ids the local LM Studio server offers (loaded models first in LM Studio's own order)."""
    from openai import OpenAI
    c = OpenAI(base_url=base_url or os.environ.get("LMSTUDIO_BASE_URL", LMSTUDIO_URL), api_key="lm-studio",
               max_retries=0, timeout=10)
    return [m.id for m in c.models.list().data if "embed" not in m.id.lower()]


class LMStudioModel(OpenAIModel):
    """A model served locally by LM Studio (OpenAI-compatible server, no API key, no cost).
    Start it in LM Studio > Developer > Start server, or `lms server start`; load a model with tool support
    (hammer badge, e.g. Qwen3 8B) and a context length of at least 16k tokens."""

    def __init__(self, model: str | None = None, temperature: float = 0.2, seed: int | None = None):
        from openai import OpenAI
        base = os.environ.get("LMSTUDIO_BASE_URL", LMSTUDIO_URL)
        # local models are slow; a rented GPU server (vLLM, LM Studio headless) works the same via LMSTUDIO_BASE_URL
        self.client = OpenAI(base_url=base, api_key=os.environ.get("LMSTUDIO_API_KEY", "lm-studio"), max_retries=2,
                             timeout=float(os.environ.get("RTL_CALL_TIMEOUT", "600")))
        self.max_tokens = int(os.environ.get("RTL_MAX_TOKENS", "4096"))
        if not model:
            ids = lmstudio_models(base)
            if not ids:
                raise RuntimeError("LM Studio is running but no model is loaded")
            model = ids[0]
        self.model, self.temperature, self.seed = model, temperature, seed

    def complete(self, system: str, messages: list[dict], tools: list[dict]) -> ModelReply:
        if "qwen3" in self.model.lower():
            system = system + "\n/no_think"  # Qwen3: skip long hidden reasoning; much faster on a laptop
        return super().complete(system, messages, tools)


OLLAMA_URL = "http://localhost:11434/v1"
NVIDIA_URL = "https://integrate.api.nvidia.com/v1"   # NVIDIA-hosted open models (build.nvidia.com), free credits
LOCAL_PROVIDERS = ("lmstudio", "ollama")
# open models worth trying on NVIDIA's hosted service; any model id from build.nvidia.com works
NVIDIA_MODELS = ["qwen/qwen3-coder-480b-a35b-instruct", "openai/gpt-oss-120b", "google/gemma-4-31b-it",
                 "nvidia/nemotron-3-nano-4b"]


def local_models(provider: str) -> list[str]:
    """Models a local server offers right now; [] when it is not running."""
    try:
        if provider == "ollama":
            return lmstudio_models(os.environ.get("OLLAMA_BASE_URL", OLLAMA_URL))
        return lmstudio_models()
    except Exception:
        return []


class OllamaModel(LMStudioModel):
    """A model served by Ollama (`ollama serve`, then `ollama pull <model>`). Same OpenAI-compatible API."""

    def __init__(self, model: str | None = None, temperature: float = 0.2, seed: int | None = None):
        old = os.environ.get("LMSTUDIO_BASE_URL")
        os.environ["LMSTUDIO_BASE_URL"] = os.environ.get("OLLAMA_BASE_URL", OLLAMA_URL)
        try:
            super().__init__(model, temperature, seed)
        finally:
            if old is None:
                os.environ.pop("LMSTUDIO_BASE_URL", None)
            else:
                os.environ["LMSTUDIO_BASE_URL"] = old


class EndpointModel(OpenAIModel):
    """Any OpenAI-compatible server that is not on this computer:
      provider "nvidia": NVIDIA's hosted open models (key NVIDIA_API_KEY from build.nvidia.com)
      provider "custom": your own server, e.g. a rented GPU running vLLM or Ollama
                         (CUSTOM_BASE_URL like http://<server>:8000/v1, optional CUSTOM_API_KEY)
    The code you debug is sent to that server, so the app labels these as not local."""

    def __init__(self, provider: str, model: str | None = None, temperature: float = 0.2, seed: int | None = None):
        from openai import OpenAI
        if provider == "nvidia":
            base, key = os.environ.get("NVIDIA_BASE_URL", NVIDIA_URL), os.environ.get("NVIDIA_API_KEY", "")
            if not key:
                raise RuntimeError("NVIDIA_API_KEY is not set (get a free key at build.nvidia.com)")
            model = model or NVIDIA_MODELS[0]
        else:
            base, key = os.environ.get("CUSTOM_BASE_URL", ""), os.environ.get("CUSTOM_API_KEY", "none")
            if not base:
                raise RuntimeError("CUSTOM_BASE_URL is not set (the address of your model server, ending in /v1)")
            if not model:
                ids = lmstudio_models(base)
                if not ids:
                    raise RuntimeError(f"no models offered by {base}")
                model = ids[0]
        self.client = OpenAI(base_url=base, api_key=key or "none", max_retries=4,
                             timeout=float(os.environ.get("RTL_CALL_TIMEOUT", "600")))
        self.max_tokens = int(os.environ.get("RTL_MAX_TOKENS", "4096"))
        self.model, self.temperature, self.seed = model, temperature, seed


class AnthropicModel:
    def __init__(self, model: str = "claude-haiku-5-5", temperature: float = 0.2, seed: int | None = None):
        import anthropic
        self.client = anthropic.Anthropic(max_retries=8, timeout=120)
        self.model, self.temperature = model, temperature

    def complete(self, system: str, messages: list[dict], tools: list[dict]) -> ModelReply:
        msgs: list[dict] = []
        for m in messages:
            if m["role"] == "assistant":
                blocks = [{"type": "text", "text": m["content"]}] if m.get("content") else []
                blocks += [{"type": "tool_use", "id": tc["id"], "name": tc["name"], "input": tc["arguments"]}
                           for tc in m.get("tool_calls", [])]
                msgs.append({"role": "assistant", "content": blocks or [{"type": "text", "text": "(no text)"}]})
            elif m["role"] == "tool":
                block = {"type": "tool_result", "tool_use_id": m["tool_call_id"], "content": m["content"]}
                if msgs and msgs[-1]["role"] == "user" and isinstance(msgs[-1]["content"], list):
                    msgs[-1]["content"].append(block)
                else:
                    msgs.append({"role": "user", "content": [block]})
            elif msgs and msgs[-1]["role"] == "user" and isinstance(msgs[-1]["content"], list):
                msgs[-1]["content"].append({"type": "text", "text": m["content"]})  # no back-to-back user turns
            else:
                msgs.append({"role": "user", "content": m["content"]})
        a_tools = [{"name": t["name"], "description": t["description"], "input_schema": t["parameters"]} for t in tools]
        t0 = time.time()
        kw = dict(model=self.model, system=system, messages=msgs, max_tokens=4096, temperature=self.temperature)
        if a_tools:
            kw["tools"] = a_tools
        r = self.client.messages.create(**kw)
        dt = time.time() - t0
        text = "".join(b.text for b in r.content if b.type == "text")
        calls = [{"id": b.id, "name": b.name, "arguments": dict(b.input)} for b in r.content if b.type == "tool_use"]
        tin, tout = r.usage.input_tokens, r.usage.output_tokens
        return ModelReply(text, calls, tin, tout, _cost(self.model, tin, tout), dt, r.stop_reason)


class ReplayModel:
    """Replays the model decisions recorded in a trace.jsonl, in order, through the REAL tools and approval gate.
    Lets anyone re-watch a recorded run with no model or key: python -m rtl_agent run --provider replay
    --model eval/results/agent_v1_k2/runs/<run_id>/trace.jsonl --workspace <copy of the case workspace> "..."."""

    def __init__(self, trace_path: str):
        self.model = f"replay:{Path(trace_path).parent.name}"
        self.calls = [json.loads(l) for l in Path(trace_path).read_text().splitlines()
                      if l.strip() and json.loads(l)["event"] == "model_call"]
        self.i = 0

    def complete(self, system: str, messages: list[dict], tools: list[dict]) -> ModelReply:
        if self.i >= len(self.calls):
            return ModelReply("", [{"id": "replay_end", "name": "finish",
                                    "arguments": {"status": "blocked", "summary": "replay ended"}}], 0, 0, 0.0, 0.0)
        e = self.calls[self.i]
        self.i += 1
        if getattr(self, "pace", 0):  # the app's replay: wait about as long as the real model took
            time.sleep(min(float(e.get("latency_s") or 1.0), 4.0) * self.pace)
        calls = [{"id": f"replay_{self.i}_{k}", "name": c["name"], "arguments": c["arguments"]}
                 for k, c in enumerate(e.get("tool_calls") or [])]
        return ModelReply(e.get("text") or "", calls, e.get("input_tokens", 0), e.get("output_tokens", 0), 0.0,
                          e.get("latency_s", 0.0), "replay")


class ScriptedModel:
    """Offline stand-in for tests: replays a fixed list of replies.

    Each item is either a dict {"text": ..., "tool_calls": [{"name", "arguments"}]} or a callable
    (messages) -> such a dict, so a script can react to tool results. Results are SIMULATED.
    """
    model = "mock"

    def __init__(self, script: list):
        self.script, self.i = list(script), 0

    def complete(self, system: str, messages: list[dict], tools: list[dict]) -> ModelReply:
        if self.i >= len(self.script):
            item = {"text": "script exhausted", "tool_calls": [
                {"name": "finish", "arguments": {"status": "blocked", "summary": "mock script exhausted"}}]}
        else:
            item = self.script[self.i]
            item = item(messages) if callable(item) else item
        self.i += 1
        calls = [{"id": f"mock_{self.i}_{k}", "name": c["name"], "arguments": c["arguments"]}
                 for k, c in enumerate(item.get("tool_calls", []))]
        n_in = sum(len(str(m.get("content", ""))) for m in messages) // 4
        return ModelReply(item.get("text", ""), calls, n_in, 50, 0.0, 0.0, "mock")


def make_model(provider: str | None = None, model: str | None = None, temperature: float = 0.2,
               seed: int | None = None, script: list | None = None):
    provider = (provider or os.environ.get("RTL_AGENT_PROVIDER", "openai")).lower()
    env_model = os.environ.get("RTL_AGENT_MODEL", "")
    if provider == "openai":
        if not model and env_model and not env_model.startswith("claude") and "/" not in env_model:
            model = env_model  # ignore local ids such as nvidia/nemotron-... left over from LM Studio use
        return OpenAIModel(model or "gpt-4o-mini", temperature, seed)
    if provider == "anthropic":
        if not model and env_model.startswith("claude"):
            model = env_model
        return AnthropicModel(model or "claude-haiku-5-5", temperature, seed)
    if provider == "lmstudio":
        if not model and env_model and not env_model.startswith(("claude", "gpt-")):
            model = env_model
        return LMStudioModel(model, temperature, seed)
    if provider == "ollama":
        if not model and env_model and not env_model.startswith(("claude", "gpt-")):
            model = env_model
        return OllamaModel(model, temperature, seed)
    if provider in ("nvidia", "custom"):
        return EndpointModel(provider, model, temperature, seed)
    if provider == "replay":
        return ReplayModel(model or os.environ.get("RTL_REPLAY_TRACE", ""))
    if provider == "mock":
        return ScriptedModel(script or [])
    raise ValueError(f"unknown provider {provider!r}")
