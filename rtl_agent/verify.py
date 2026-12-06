"""Verification helpers used by the MCP server: waveform capture, VCD reading, formal proof, regression tests.

Everything here runs external tools (Icarus Verilog, SymbiYosys) in a temporary folder and returns plain dicts.
Nothing here writes into the workspace.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

FORMAL_TIMEOUT_S = 120


# ------------------------------------------------------------------ tool discovery
def find_tool(name: str) -> str | None:
    """Find a binary on PATH, or in a usual install folder (OSS CAD Suite on Mac/Linux/Windows, Icarus on Windows)."""
    hit = shutil.which(name)
    if hit:
        return hit
    homes = [os.environ.get("OSS_CAD_SUITE", ""), str(Path.home() / "oss-cad-suite"), "/opt/oss-cad-suite",
             "C:/oss-cad-suite", "C:/iverilog"]
    for h in homes:
        for exe in (name, name + ".exe"):
            if h and (Path(h) / "bin" / exe).exists():
                return str(Path(h) / "bin" / exe)
    return None


def ensure_tools_on_path() -> None:
    """Put the folders of found tools on PATH, so every subprocess (and the MCP server) sees them."""
    for name in ("iverilog", "vvp", "sby", "yosys", "z3"):
        if shutil.which(name):
            continue
        hit = find_tool(name)
        if hit:
            os.environ["PATH"] = str(Path(hit).parent) + os.pathsep + os.environ.get("PATH", "")


def formal_available() -> bool:
    return bool(find_tool("sby") and find_tool("yosys") and (find_tool("z3") or find_tool("yices-smt2")))


def _tool_env() -> dict:
    """Environment where sby can find yosys, yosys-smtbmc and the solver next to it."""
    env = dict(os.environ)
    sby = find_tool("sby")
    if sby:
        env["PATH"] = str(Path(sby).parent) + os.pathsep + env.get("PATH", "")
    return env


# ------------------------------------------------------------------ VCD
def parse_vcd(text: str) -> tuple[dict, list]:
    """Return ({id: (scope_path, name, width)}, [(time, id, value), ...])."""
    sigs, changes, scope = {}, [], []
    t = 0
    in_defs = True
    toks = iter(text.split("\n"))
    for line in toks:
        line = line.strip()
        if not line:
            continue
        if in_defs:
            if line.startswith("$scope"):
                scope.append(line.split()[2])
            elif line.startswith("$upscope"):
                scope.pop()
            elif line.startswith("$var"):
                p = line.split()
                width, ident, name = int(p[2]), p[3], p[4]
                sigs.setdefault(ident, (".".join(scope), name, width))
            elif line.startswith("$enddefinitions"):
                in_defs = False
            continue
        if line.startswith("#"):
            t = int(line[1:])
        elif line.startswith("$"):
            continue
        elif line[0] in "bBrR":
            val, ident = line[1:].split()
            changes.append((t, ident, val))
        elif line[0] in "01xXzZ":
            changes.append((t, line[1:], line[0]))
    return sigs, changes


def fmt_val(v: str, width: int) -> str:
    v = v.lower()
    if any(c in v for c in "xz"):
        return "x" if width == 1 else v
    n = int(v, 2)
    return str(n) if width <= 4 else (str(n) if width <= 8 else hex(n))


def table_from_vcd(text: str, scope: str | None, signals: list[str] | None, clock: str | None,
                   start: int = 0, max_rows: int = 40, skip_names=()) -> dict:
    """Sample signals into a cycle table.
    clock given: one row per rising edge, holding the values just BEFORE that edge (what the flops see).
    no clock: one row per time point where something changed."""
    sigs, changes = parse_vcd(text)
    chosen = {}
    for ident, (sc, name, w) in sigs.items():
        if name in skip_names or name.startswith("$"):
            continue
        if signals:
            full = f"{sc}.{name}"
            if any(full.endswith(s) or name == s for s in signals):
                chosen.setdefault(full if any(s.count(".") for s in signals) else name, (ident, w))
        elif scope is not None and sc == scope:
            chosen.setdefault(name, (ident, w))
    clk_id = None
    if clock:
        for ident, (sc, name, w) in sigs.items():
            if name == clock and (scope is None or sc == scope):
                clk_id = ident
                break
    cur, rows = {}, []
    times = sorted({c[0] for c in changes})
    by_t = {}
    for c in changes:
        by_t.setdefault(c[0], []).append(c)
    prev_clk = None
    for tm in times:
        if clk_id:
            new_clk = next((v for (_, i, v) in by_t[tm] if i == clk_id), prev_clk)
            if prev_clk == "0" and new_clk == "1":
                rows.append({n: fmt_val(cur.get(i, "x"), w) for n, (i, w) in chosen.items()} | {"_t": tm})
            prev_clk = new_clk
        for (_, i, v) in by_t[tm]:
            cur[i] = v
        if not clk_id:
            rows.append({n: fmt_val(cur.get(i, "x"), w) for n, (i, w) in chosen.items()} | {"_t": tm})
    names = sorted(chosen)
    total = len(rows)
    rows = rows[start:start + max_rows]
    unit = "cycle" if clk_id else "time"
    header = f"{unit:>6} | " + " | ".join(f"{n:>6}" for n in names)
    lines = [header, "-" * len(header)]
    for k, r in enumerate(rows):
        label = start + k if clk_id else r["_t"]
        lines.append(f"{label:>6} | " + " | ".join(f"{r.get(n, '?'):>6}" for n in names))
    return {"signals": names, "rows_total": total, "rows_shown": len(rows), "start": start,
            "sampled": "just before each rising clock edge" if clk_id else "at each change", "table": "\n".join(lines)}


# ------------------------------------------------------------------ waveforms from simulation
def top_module(path: Path) -> str:
    m = re.search(r"^\s*module\s+(\w+)", path.read_text(errors="replace"), re.M)
    return m.group(1) if m else "tb"


def waveform(rtl: list[str], tb: Path, cwd: Path, signals: list[str] | None, start: int, max_rows: int,
             timeout: int = 10) -> dict:
    top = top_module(tb)
    with tempfile.TemporaryDirectory() as td:
        vcd = Path(td) / "w.vcd"
        dump = Path(td) / "waves.v"
        dump.write_text(f'module __waves; initial begin $dumpfile("{vcd}"); $dumpvars(0, {top}); end endmodule\n')
        out = Path(td) / "sim.vvp"
        c = subprocess.run(["iverilog", "-g2012", "-o", str(out), "-s", top, "-s", "__waves", *rtl, str(tb), str(dump)],
                           capture_output=True, text=True, cwd=cwd, timeout=timeout)
        if c.returncode:
            return {"ok": False, "stage": "compile", "output": (c.stdout + c.stderr)[:2000]}
        try:
            r = subprocess.run(["vvp", "-n", str(out)], capture_output=True, text=True, cwd=cwd, timeout=timeout)
        except subprocess.TimeoutExpired:
            return {"ok": False, "stage": "simulate", "output": "simulation timeout"}
        if not vcd.exists():
            return {"ok": False, "stage": "simulate", "output": "no waveform produced"}
        text = vcd.read_text(errors="replace")
        sigs, _ = parse_vcd(text)
        has_clk = any(n == "clk" and sc == top for sc, n, _ in sigs.values())
        tab = table_from_vcd(text, top, signals, "clk" if has_clk else None, start, max_rows,
                             skip_names=("errors", "i", "j", "clk"))
        log = [l for l in r.stdout.splitlines() if l.strip()][:8]
        return {"ok": True, "testbench_top": top, **tab, "sim_log_head": "\n".join(log)}


# ------------------------------------------------------------------ full waveform data (desktop app viewer)
def _vcd_vars(text: str) -> list[tuple[str, str, str, str, int]]:
    """[(ident, scope, name, kind, width)] from a VCD header."""
    out, scope = [], []
    for line in text.split("$enddefinitions")[0].splitlines():
        line = line.strip()
        if line.startswith("$scope"):
            scope.append(line.split()[2])
        elif line.startswith("$upscope"):
            scope.pop()
        elif line.startswith("$var"):
            p = line.split()
            out.append((p[3], ".".join(scope), p[4], p[1], int(p[2])))
    return out


def wave_from_vcd(text: str, top: str, max_cycles: int = 400) -> dict:
    """Every signal of the testbench top and of its sub-modules, sampled once per clock cycle (the value just
    before each rising edge, like the agent's read_waveform) or at each change when there is no clock.
    Values are binary strings so the viewer can show them as hex, decimal or binary."""
    vars_ = _vcd_vars(text)
    _, changes = parse_vcd(text)
    keep, seen = [], set()
    for ident, sc, name, kind, w in vars_:
        if kind in ("integer", "real", "event", "parameter") or name.startswith("$") or w > 64:
            continue
        if sc == top:
            group = "tb"
        elif sc.startswith(top + ".") and sc.count(".") == 1:
            group = sc.split(".", 1)[1]
        else:
            continue
        key = name if group == "tb" else f"{group}.{name}"
        if key in seen:
            continue
        seen.add(key)
        keep.append({"id": ident, "name": key, "short": name, "group": group, "width": w})
    tb_names = {k["short"] for k in keep if k["group"] == "tb"}
    keep = [k for k in keep if k["group"] == "tb" or k["short"] not in tb_names]  # ports repeat tb wires
    clk = next((k for k in keep if k["group"] == "tb" and k["short"] == "clk"), None)
    by_t: dict[int, list] = {}
    for t, i, v in changes:
        by_t.setdefault(t, []).append((i, v))
    cur, rows, times, prev = {}, [], [], None
    for tm in sorted(by_t):
        if clk:
            new = next((v for i, v in by_t[tm] if i == clk["id"]), prev)
            if prev == "0" and new == "1":
                rows.append([cur.get(k["id"], "x") for k in keep])
                times.append(tm)
            prev = new
        for i, v in by_t[tm]:
            cur[i] = v.lower()
        if not clk:
            rows.append([cur.get(k["id"], "x") for k in keep])
            times.append(tm)
        if len(rows) >= max_cycles:
            break
    sigs = []
    for j, k in enumerate(keep):
        if clk and k is clk:
            continue
        vals = []
        for r in rows:
            v = r[j]
            vals.append(v if len(v) >= k["width"] or set(v) <= {"x", "z"} else v.rjust(k["width"], "0"))
        sigs.append({"name": k["name"], "group": k["group"], "width": k["width"], "values": vals})
    return {"unit": "cycle" if clk else "time", "count": len(rows), "times": times, "signals": sigs,
            "truncated": len(rows) >= max_cycles}


def wave_data(rtl: list[str], tb: Path, cwd: Path, timeout: int = 10, max_cycles: int = 400,
              with_vcd: bool = False) -> dict:
    top = top_module(tb)
    with tempfile.TemporaryDirectory() as td:
        vcd = Path(td) / "w.vcd"
        dump = Path(td) / "waves.v"
        dump.write_text(f'module __waves; initial begin $dumpfile("{vcd.as_posix()}"); $dumpvars(0, {top}); end endmodule\n')
        out = Path(td) / "sim.vvp"
        c = subprocess.run(["iverilog", "-g2012", "-o", str(out), "-s", top, "-s", "__waves", *rtl, str(tb), str(dump)],
                           capture_output=True, text=True, cwd=cwd, timeout=timeout)
        if c.returncode:
            return {"ok": False, "stage": "compile", "output": (c.stdout + c.stderr)[:2000]}
        try:
            r = subprocess.run(["vvp", "-n", str(out)], capture_output=True, text=True, cwd=cwd, timeout=timeout)
        except subprocess.TimeoutExpired:
            return {"ok": False, "stage": "simulate", "output": "simulation timeout"}
        if not vcd.exists():
            return {"ok": False, "stage": "simulate", "output": "no waveform produced"}
        text = vcd.read_text(errors="replace")
        log = r.stdout
        result = "PASSED" if "TEST PASSED" in log else "FAILED" if "TEST FAILED" in log else "UNKNOWN"
        res = {"ok": True, "testbench_top": top, "result": result, "log": log[-3000:], **wave_from_vcd(text, top, max_cycles)}
        src = tb.read_text(errors="replace")

        def order(sig):  # testbench signals in the order the testbench declares them, then sub-module signals
            m = re.search(r"\b" + re.escape(sig["name"].split(".")[-1]) + r"\b", src)
            return (sig["group"] != "tb", m.start() if m and sig["group"] == "tb" else 0, sig["name"])
        res["signals"].sort(key=order)
        if with_vcd:
            res["vcd"] = text
        return res


# ------------------------------------------------------------------ formal
def formal(rtl: list[str], props: Path, depth: int | None = None, timeout: int = FORMAL_TIMEOUT_S) -> dict:
    """Prove the assertions in a props module (SymbiYosys + SMT solver). PROVEN / FAILED / UNKNOWN / UNAVAILABLE.
    Combinational properties need depth 2; sequential ones get 20 cycles of k-induction."""
    if depth is None:
        depth = 20 if "posedge" in props.read_text(errors="replace") else 2
    if not formal_available():
        return {"ok": True, "result": "UNAVAILABLE",
                "output": "formal tools (sby, yosys, z3) not installed; see docs/FORMAL.md"}
    top = top_module(props)
    solver = "z3" if find_tool("z3") else "yices"
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        names = []
        for i, src in enumerate([*rtl, str(props)]):
            dst = td / f"f{i}_{Path(src).name}"
            shutil.copy(src, dst)
            names.append(dst.name)
        reads = "\n".join(f"read -formal {'-sv ' if n.endswith('.sv') else ''}{n}" for n in names)
        (td / "p.sby").write_text(
            f"[options]\nmode prove\ndepth {depth}\n\n[engines]\nsmtbmc {solver}\n\n[script]\n{reads}\n"
            f"prep -top {top}\n\n[files]\n" + "\n".join(names) + "\n")
        try:
            r = subprocess.run([find_tool("sby"), "-f", "p.sby"], capture_output=True, text=True, cwd=td,
                               timeout=timeout, env=_tool_env())
        except subprocess.TimeoutExpired:
            return {"ok": True, "result": "UNKNOWN", "output": f"formal check exceeded {timeout}s"}
        log = r.stdout + r.stderr
        if "DONE (PASS" in log:
            return {"ok": True, "result": "PROVEN",
                    "output": f"all assertions in {props.name} hold for every input sequence (k-induction, depth {depth})"}
        if "DONE (FAIL" not in log:
            err = [l for l in log.splitlines() if "ERROR" in l or "rror" in l][:6]
            return {"ok": True, "result": "UNKNOWN", "output": "\n".join(err) or log[-1500:]}
        prop_lines = props.read_text(errors="replace").splitlines()
        failed, seen = [], set()
        steps = re.findall(r"Checking assertions in step (\d+)", log)
        default_step = int(steps[-1]) if steps else 0
        # newer SymbiYosys prints "... in step N"; older versions leave it out
        for m in re.finditer(r"failed assertion \S+ at \S+?:(\d+)\.\d+-(\d+)\.\d+(?: in step (\d+))?", log):
            a, b = int(m.group(1)), int(m.group(2))
            if (a, b) in seen:
                continue
            seen.add((a, b))
            src = " ".join(prop_lines[i - 1].strip() for i in range(a, b + 1) if 0 < i <= len(prop_lines))
            src = src[src.find("assert"):] if "assert" in src else src
            failed.append({"line": b, "assertion": src[:200],
                           "step": int(m.group(3)) if m.group(3) else default_step})
        trace = td / "p" / "engine_0" / "trace.vcd"
        cex = {}
        if trace.exists():
            text = trace.read_text(errors="replace")
            cex = table_from_vcd(text, top, None, None, 0, 40, skip_names=("f_past_valid", "smt_clock", "smt_step", "clk"))
            # one row per solver step: keep only the rows at step times (multiples of 10)
            lines = cex["table"].splitlines()
            keep = lines[:2] + [l for l in lines[2:] if int(l.split("|")[0]) % 10 == 0]
            cex["table"] = "\n".join(l.replace(l.split("|")[0], f"{int(l.split('|')[0]) // 10:>6} ", 1)
                                     if i >= 2 else l.replace("  time", "  step", 1) for i, l in enumerate(keep))
        return {"ok": True, "result": "FAILED", "failed_assertions": failed[:6],
                "counterexample": cex.get("table", "(no trace)"),
                "output": "an input sequence violates the properties; the counterexample shows it step by step"}


# ------------------------------------------------------------------ regression tests
def run_tb(rtl: list[str], tb: Path, cwd: Path, timeout: int = 10) -> str:
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "t.vvp"
        c = subprocess.run(["iverilog", "-g2012", "-o", str(out), *rtl, str(tb)], capture_output=True, text=True,
                           cwd=cwd, timeout=timeout)
        if c.returncode:
            return "COMPILE_ERROR: " + (c.stdout + c.stderr)[:300]
        try:
            r = subprocess.run(["vvp", "-n", str(out)], capture_output=True, text=True, cwd=cwd, timeout=timeout)
        except subprocess.TimeoutExpired:
            return "TIMEOUT"
        if "TEST FAILED" in r.stdout:
            return "FAILED"
        if "TEST PASSED" in r.stdout:
            return "PASSED"
        return "UNKNOWN"
