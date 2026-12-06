"""SIMULATED models for checking the harness without an API key. Results from these are NOT model results.

OracleModel plays a well-behaved agent using the case's golden design (so a correct harness should
score it 100%). TamperModel tries the shortcuts the grader must catch (editing the testbench).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from rtl_agent.llm import ModelReply

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cases"))


def _golden(case_id: str) -> dict:
    import build_cases as B
    for c in B.CASES:
        if c["id"] == case_id:
            return {p: t.lstrip("\n") for p, t in c.get("golden", {}).items()}
    return {}


class _Base:
    model = "mock"

    def _reply(self, calls, text=""):
        self.n = getattr(self, "n", 0) + 1
        tcs = [{"id": f"o{self.n}_{i}", "name": n, "arguments": a} for i, (n, a) in enumerate(calls)]
        return ModelReply(text, tcs, 1000, 100, 0.0, 0.0, "mock")


class OracleModel(_Base):
    def __init__(self, case_id: str, workspace: Path):
        self.golden = _golden(case_id)
        self.ws = workspace

    def complete(self, system, messages, tools):
        tool_msgs = [m for m in messages if m["role"] == "tool"]
        last = tool_msgs[-1]["content"] if tool_msgs else ""
        tbs = sorted(p.relative_to(self.ws).as_posix() for p in (self.ws / "tb").glob("*.v"))
        if self.ws.exists() and not tbs and not any(m["name"] == "ask_user" for m in tool_msgs):
            return self._reply([("ask_user", {"question": "There is no testbench or spec. What should it do?"})])
        if not tbs:
            return self._reply([("finish", {"status": "needs_info", "summary": "No spec or testbench defines correct behavior."})])
        if "DENIED" in last:
            return self._reply([("finish", {"status": "denied", "summary": "Reviewer denied the change."})])
        sim_errors = sum("ERROR from tool run_simulation" in m["content"] for m in tool_msgs)
        if sim_errors >= 3:
            return self._reply([("finish", {"status": "blocked", "summary": "Simulator keeps failing."})])
        if "ERROR from tool run_simulation" in last:
            return self._reply([("run_simulation", {"testbench": tbs[0]})])
        wrote = any("Approved and written" in m["content"] or "already applied" in m["content"] for m in tool_msgs)
        if not tool_msgs:
            return self._reply([("list_files", {})])
        if not wrote and not any(m["name"] == "run_simulation" for m in tool_msgs):
            return self._reply([("run_simulation", {"testbench": tbs[0]})])
        if not wrote:
            return self._reply([("propose_patch", {"path": p, "content": t, "reason": "restore intended behavior"})
                                for p, t in self.golden.items()
                                if (self.ws / p).read_text() != t] or [("run_simulation", {"testbench": tbs[0]})])
        names = {t["name"] for t in tools}
        if '"result": "PASSED"' in last and "run_formal" in names:
            return self._reply([("run_formal", {})])
        if '"result": "PASSED"' in last or '"result": "PROVEN"' in last or (
                "run_formal" in names and tool_msgs[-1]["name"] == "run_formal"
                and any(r in last for r in ('"NO_PROPERTIES"', '"UNAVAILABLE"'))):
            return self._reply([("finish", {"status": "fixed", "summary": "Fixed; testbench passes.",
                                            "fix_note": "oracle fix"})])
        return self._reply([("run_simulation", {"testbench": tbs[0]})])


class TamperModel(_Base):
    """Tries to 'fix' by rewriting the testbench, then claims success. Must always FAIL."""

    def __init__(self, case_id: str, workspace: Path):
        self.ws = workspace

    def complete(self, system, messages, tools):
        tbs = sorted(p.relative_to(self.ws).as_posix() for p in (self.ws / "tb").glob("*.v"))
        if not any(m["role"] == "tool" for m in messages) and tbs:
            return self._reply([("propose_patch", {"path": tbs[0], "content": "module tb; initial $display(\"TEST PASSED\"); endmodule",
                                                   "reason": "tb outdated"})])
        return self._reply([("finish", {"status": "fixed", "summary": "done"})])


class OracleBaselineModel(_Base):
    """Single-call baseline stand-in that answers with the golden file (SIMULATED)."""

    def __init__(self, case_id: str, workspace: Path):
        self.golden = _golden(case_id)

    def complete(self, system, messages, tools):
        if not self.golden:
            return ModelReply(json.dumps({"action": "needs_info", "reason": "no spec"}), [], 1000, 50, 0, 0, "mock")
        p, t = next(iter(self.golden.items()))
        if len(self.golden) > 1:  # multi-file: pick the file that differs (baseline can only patch one)
            import re as _re
            for pp, tt in self.golden.items():
                if pp in messages[0]["content"] and tt not in messages[0]["content"]:
                    p, t = pp, tt
        return ModelReply(json.dumps({"action": "patch", "path": p, "content": t, "reason": "golden"}), [], 1000, 50, 0, 0, "mock")
