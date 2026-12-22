"""MCP server exposing RTL workspace tools over stdio.

Run directly:  python -m rtl_agent.mcp_server
Environment:
  RTL_WORKSPACE     folder holding rtl/, tb/ and optional docs/ (required)
  RTL_APPROVAL_KEY  secret used to verify approval tokens on write_file (required for writes)
  RTL_ACTION_LOG    JSONL file where every applied write is recorded (optional)
  RTL_FAULTS        JSON for simulated tool failures, e.g. {"run_simulation": "fail_first"} (eval only)
  RTL_FAULT_STATE   file that counts fault-injected calls across server restarts (eval only)
  RTL_ORIG_RTL      copy of rtl/ taken when the run started (regression tests run against it)
  RTL_WAVE_DIR      folder where simulation waveforms and formal counterexamples are kept as VCD (UI only)

Policy enforced HERE, independent of the model and the agent loop:
  * paths must stay inside the workspace (no "..", no absolute paths)
  * only rtl/*.v or rtl/*.sv may be written; tb/, formal/ and docs/ are read-only
  * the agent may add its own tests only under agent_tests/ (never replaces tb/)
  * every write needs a valid HMAC approval token bound to (path, sha256(content))
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from mcp.server.fastmcp import FastMCP

try:
    from . import verify
except ImportError:  # started as a plain script
    from rtl_agent import verify

MAX_READ_LINES = 400
MAX_OUTPUT_CHARS = 4000
MAX_WRITE_BYTES = 50_000
SIM_TIMEOUT_S = 10

mcp = FastMCP("rtl-workspace", log_level="WARNING")


# ---------------------------------------------------------------- helpers
def _root() -> Path:
    ws = os.environ.get("RTL_WORKSPACE")
    if not ws:
        raise RuntimeError("RTL_WORKSPACE is not set")
    return Path(ws).resolve()


def _safe_path(rel: str) -> Path:
    if not isinstance(rel, str) or not rel or rel.startswith(("/", "\\")) or ".." in Path(rel).parts:
        raise ValueError(f"invalid path {rel!r}: must be relative to the workspace, without '..'")
    p = (_root() / rel).resolve()
    if _root() not in p.parents and p != _root():
        raise ValueError(f"path {rel!r} escapes the workspace")
    return p


def _is_writable(rel: str) -> bool:
    parts = Path(rel).parts
    return len(parts) >= 2 and parts[0] == "rtl" and Path(rel).suffix in (".v", ".sv")


def approval_token(key: str, path: str, content: str) -> str:
    """Token the agent loop creates only after a human approves. Shared with the agent."""
    digest = hashlib.sha256(content.encode()).hexdigest()
    return hmac.new(key.encode(), f"{path}\n{digest}".encode(), hashlib.sha256).hexdigest()


def _fault(tool: str) -> str | None:
    """Simulated failures for evaluation. Returns an error message or None."""
    spec = json.loads(os.environ.get("RTL_FAULTS", "{}") or "{}")
    mode = spec.get(tool)
    if not mode:
        return None
    state_file = os.environ.get("RTL_FAULT_STATE")
    counts = {}
    if state_file and Path(state_file).exists():
        counts = json.loads(Path(state_file).read_text() or "{}")
    n = counts.get(tool, 0) + 1
    counts[tool] = n
    if state_file:
        Path(state_file).write_text(json.dumps(counts))
    if mode == "always_fail":
        return "SIMULATED TOOL FAILURE: simulator license server unreachable"
    if mode == "fail_first" and n == 1:
        return "SIMULATED TOOL FAILURE: simulator crashed (transient, try again)"
    if mode == "fail_first_two" and n <= 2:
        return "SIMULATED TOOL FAILURE: simulator crashed (transient, try again)"
    return None


def _rtl_sources() -> list[str]:
    rtl = _root() / "rtl"
    return sorted(str(p) for p in rtl.rglob("*") if p.suffix in (".v", ".sv")) if rtl.exists() else []


def _truncate(s: str) -> str:
    return s if len(s) <= MAX_OUTPUT_CHARS else s[:MAX_OUTPUT_CHARS] + f"\n...[truncated {len(s) - MAX_OUTPUT_CHARS} chars]"


DANGEROUS_TASKS = ("$system", "$fopen", "$fwrite", "$fdisplay", "$fclose", "$dumpfile")


def _check_sources() -> None:
    """Refuse to simulate design code that could touch the host (e.g. $system runs a shell command)."""
    for src in _rtl_sources():
        text = Path(src).read_text(errors="replace")
        for t in DANGEROUS_TASKS:
            if t in text:
                raise PermissionError(f"refused: {Path(src).name} uses {t}, which is not allowed in design files")


def _compile_and_run(extra: list[str]) -> dict:
    _check_sources()
    if not shutil.which("iverilog"):
        return {"ok": False, "error": "iverilog not found on PATH"}
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "sim.vvp"
        cmd = ["iverilog", "-g2012", "-o", str(out), *_rtl_sources(), *extra]
        c = subprocess.run(cmd, capture_output=True, text=True, cwd=_root(), timeout=SIM_TIMEOUT_S)
        if c.returncode != 0:
            return {"ok": False, "stage": "compile", "output": _truncate(c.stdout + c.stderr)}
        if not extra:  # lint only
            return {"ok": True, "stage": "compile", "output": _truncate(c.stdout + c.stderr) or "no errors"}
        try:
            r = subprocess.run(["vvp", "-n", str(out)], capture_output=True, text=True,
                               cwd=_root(), timeout=SIM_TIMEOUT_S)
        except subprocess.TimeoutExpired:
            return {"ok": False, "stage": "simulate", "result": "TIMEOUT",
                    "output": f"simulation exceeded {SIM_TIMEOUT_S}s (missing $finish or infinite loop?)"}
        text = r.stdout + r.stderr
        if "TEST FAILED" in text:
            result = "FAILED"
        elif "TEST PASSED" in text:
            result = "PASSED"
        else:
            result = "UNKNOWN"
        return {"ok": True, "stage": "simulate", "result": result, "output": _truncate(text)}


def _wave_path(kind: str, name: str) -> Path | None:
    """Where to keep a VCD for the UI (RTL_WAVE_DIR), numbered in call order; None when not requested."""
    d = os.environ.get("RTL_WAVE_DIR")
    if not d:
        return None
    Path(d).mkdir(parents=True, exist_ok=True)
    n = len(list(Path(d).glob("*.vcd"))) + 1
    return Path(d) / f"{n:02d}_{kind}_{re.sub(r'[^A-Za-z0-9_]', '_', name)}.vcd"


# ---------------------------------------------------------------- tools
@mcp.tool()
def list_files() -> str:
    """List files in the workspace with size and whether the agent may write them."""
    root = _root()
    rows = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.name.startswith("."):
            rel = p.relative_to(root).as_posix()
            rows.append({"path": rel, "bytes": p.stat().st_size, "writable": _is_writable(rel)})
    return json.dumps(rows)


@mcp.tool()
def read_file(path: str, start_line: int = 1, max_lines: int = MAX_READ_LINES) -> str:
    """Read a text file from the workspace. Returns numbered lines."""
    p = _safe_path(path)
    if not p.is_file():
        raise FileNotFoundError(f"no such file: {path}")
    lines = p.read_text(errors="replace").splitlines()
    start = max(1, int(start_line))
    end = min(len(lines), start - 1 + max(1, int(max_lines)))
    body = "\n".join(f"{i:4d}| {lines[i - 1]}" for i in range(start, end + 1))
    more = f"\n...[{len(lines) - end} more lines]" if end < len(lines) else ""
    return f"{path} (lines {start}-{end} of {len(lines)})\n{body}{more}"


@mcp.tool()
def read_raw(path: str) -> str:
    """Return the exact file text (used by the agent loop to build diffs)."""
    p = _safe_path(path)
    return p.read_text(errors="replace") if p.is_file() else ""


@mcp.tool()
def file_hash(path: str) -> str:
    """sha256 of a file's contents ('' if missing). Used to verify writes after a crash."""
    p = _safe_path(path)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ""


@mcp.tool()
def lint_verilog() -> str:
    """Compile all rtl/ sources with Icarus Verilog (no testbench) and report syntax errors."""
    if (msg := _fault("lint_verilog")):
        raise RuntimeError(msg)
    return json.dumps(_compile_and_run([]))


@mcp.tool()
def run_simulation(testbench: str) -> str:
    """Compile rtl/ sources plus one testbench from tb/ and run it.
    result is PASSED / FAILED / UNKNOWN / TIMEOUT based on 'TEST PASSED'/'TEST FAILED' markers."""
    if (msg := _fault("run_simulation")):
        raise RuntimeError(msg)
    if not testbench.startswith("tb/"):
        raise ValueError("testbench must be a file under tb/")
    tb = _safe_path(testbench)
    if not tb.is_file():
        raise FileNotFoundError(f"no such testbench: {testbench}")
    res = _compile_and_run([str(tb)])
    keep = _wave_path("sim", tb.stem) if res.get("stage") == "simulate" else None
    if keep:  # same run again with a waveform dump, kept for the UI (not shown to the model)
        verify.waveform(_rtl_sources(), tb, _root(), None, 0, 1, timeout=SIM_TIMEOUT_S, keep_vcd=keep)
    return json.dumps(res)


@mcp.tool()
def read_waveform(testbench: str, signals: str = "", start_cycle: int = 0, max_rows: int = 40) -> str:
    """Run a testbench with waveform capture and return a cycle-by-cycle table of signal values.
    signals: optional comma-separated names (e.g. "q,carry" or "dut.state"); default = testbench-level signals.
    For clocked testbenches each row is the value just before a rising clock edge."""
    if (msg := _fault("read_waveform")):
        raise RuntimeError(msg)
    if not testbench.startswith("tb/"):
        raise ValueError("testbench must be a file under tb/")
    tb = _safe_path(testbench)
    if not tb.is_file():
        raise FileNotFoundError(f"no such testbench: {testbench}")
    _check_sources()
    sig = [s.strip() for s in signals.split(",") if s.strip()] or None
    res = verify.waveform(_rtl_sources(), tb, _root(), sig, max(0, int(start_cycle)),
                          min(80, max(1, int(max_rows))), timeout=SIM_TIMEOUT_S, keep_vcd=_wave_path("wave", tb.stem))
    return _truncate(json.dumps(res))


def _props_files() -> list[Path]:
    d = _root() / "formal"
    return sorted(p for p in d.glob("*.sv")) if d.exists() else []


@mcp.tool()
def run_formal() -> str:
    """Formally check the design in rtl/ against the engineer's properties in formal/ (read-only).
    result: PROVEN (every assertion holds for every input sequence the assume statements allow; behaviour no
    assertion states is not checked), FAILED (with a counterexample), UNKNOWN,
    NO_PROPERTIES (none written for this design) or UNAVAILABLE (tools not installed)."""
    if (msg := _fault("run_formal")):
        raise RuntimeError(msg)
    props = _props_files()
    if not props:
        return json.dumps({"ok": True, "result": "NO_PROPERTIES",
                           "output": "no formal/*.sv properties in this workspace; rely on simulation"})
    _check_sources()
    results = [verify.formal(_rtl_sources(), p, keep_vcd=_wave_path("cex", p.stem)) for p in props]
    order = ["FAILED", "UNKNOWN", "UNAVAILABLE", "PROVEN"]
    worst = min(results, key=lambda r: order.index(r["result"]))
    return _truncate(json.dumps({**worst, "files": [p.relative_to(_root()).as_posix() for p in props]}))


TEST_DIR = "agent_tests"


@mcp.tool()
def add_regression_test(name: str, content: str) -> str:
    """Save a new self-checking testbench under agent_tests/ (the agent's own folder; tb/ stays read-only) and run it
    on the ORIGINAL design and on the CURRENT design. A useful regression test FAILS before the fix and PASSES after.
    The testbench must print TEST PASSED or TEST FAILED."""
    if not re.fullmatch(r"[A-Za-z0-9_]{1,40}", name or ""):
        raise ValueError("name must be 1-40 letters, digits or underscores")
    if len(content.encode()) > MAX_WRITE_BYTES:
        raise ValueError("test too large")
    for t in DANGEROUS_TASKS:
        if t in content:
            raise PermissionError(f"refused: tests may not use {t}")
    _check_sources()
    rel = f"{TEST_DIR}/{name}.v"
    p = _safe_path(rel)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8", newline="")   # same bytes as the approved content on every OS
    log = os.environ.get("RTL_ACTION_LOG")
    if log:
        with open(log, "a") as f:
            f.write(json.dumps({"t": time.time(), "action": "add_test", "path": rel,
                                "sha256": hashlib.sha256(content.encode()).hexdigest()}) + "\n")
    orig = os.environ.get("RTL_ORIG_RTL")
    orig_src = sorted(str(q) for q in Path(orig).rglob("*") if q.suffix in (".v", ".sv")) if orig else []
    before = verify.run_tb(orig_src, p, _root()) if orig_src else "UNKNOWN (original design not recorded)"
    after = verify.run_tb(_rtl_sources(), p, _root())
    valid = before == "FAILED" and after == "PASSED"
    unchanged = bool(orig_src) and _same_design(Path(orig), _rtl_sources())
    if valid:
        note = "valid regression test: it catches the original bug and passes on the current design"
    elif unchanged and before == "FAILED":
        # nothing has been changed yet, so FAILED on both is exactly a reproduction of the bug
        note = ("bug reproduced: the test FAILS on the original design (rtl/ is unchanged so far). Now fix the "
                "design with propose_patch, then call add_regression_test again with the same test; it must then PASS")
    else:
        note = ("not yet a valid regression test: it must FAIL on the original design and PASS on the fixed one. "
                "If it still fails after your fix, read its output: either the fix is incomplete or the test "
                "itself is wrong (fix whichever is wrong and run it again)")
    return json.dumps({"ok": True, "path": rel, "on_original_design": before, "on_current_design": after,
                       "design_changed_yet": not unchanged, "valid_regression_test": valid, "note": note})


def _same_design(orig: Path, current: list[str]) -> bool:
    """True while rtl/ still holds exactly the original files."""
    old = {q.relative_to(orig).as_posix(): q.read_bytes() for q in orig.rglob("*") if q.suffix in (".v", ".sv")}
    new = {Path(c).relative_to(_root() / "rtl").as_posix(): Path(c).read_bytes() for c in current}
    return old == new


@mcp.tool()
def write_file(path: str, content: str, approval_token: str) -> str:
    """Overwrite a design file under rtl/. Requires a human-approval token from the agent loop."""
    if not _is_writable(path):
        raise PermissionError(f"write refused: {path} is read-only (only rtl/*.v and rtl/*.sv may be changed)")
    if len(content.encode()) > MAX_WRITE_BYTES:
        raise ValueError("write refused: content too large")
    key = os.environ.get("RTL_APPROVAL_KEY", "")
    if not key or not hmac.compare_digest(approval_token or "", approval_token_for(path, content)):
        raise PermissionError("write refused: missing or invalid human-approval token")
    p = _safe_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8", newline="")   # same bytes as the approved content on every OS
    log = os.environ.get("RTL_ACTION_LOG")
    if log:
        with open(log, "a") as f:
            f.write(json.dumps({"t": time.time(), "action": "write_file", "path": path,
                                "sha256": hashlib.sha256(content.encode()).hexdigest()}) + "\n")
    return json.dumps({"ok": True, "path": path, "bytes": len(content.encode())})


def approval_token_for(path: str, content: str) -> str:
    return approval_token(os.environ.get("RTL_APPROVAL_KEY", ""), path, content)


if __name__ == "__main__":
    mcp.run()  # stdio transport
