"""Turn a VCD into the JSON the UI's waveform panel draws: signals, value changes, cycle edges and markers.

Three kinds of VCD reach the UI:
  sim / wave  the visible testbench, as the agent ran it (scope = testbench top)
  cex         a formal counterexample from SymbiYosys (scope = the properties module; one step per 10 time units)
  hidden      the independent reference test after the run (scope hidden_tb; <out>_dut / <out>_ref pairs)
"""
from __future__ import annotations

import re
from pathlib import Path

from ..verify import parse_vcd

SKIP = re.compile(r"^(\$|_|smt_|f_past_valid$|i$|j$|k$)")


def _scope_of(sigs: dict, kind: str) -> str:
    scopes = [sc for sc, _, _ in sigs.values()]
    if kind == "hidden":
        return "hidden_tb"
    if kind == "cex":  # the properties module is the top scope (the one without a dot)
        tops = sorted({s for s in scopes if "." not in s}, key=scopes.count, reverse=True)
        return tops[0] if tops else ""
    return min(scopes, key=lambda s: (s.count("."), -scopes.count(s))) if scopes else ""


def vcd_to_json(path: Path, kind: str, window_cycles: int = 40) -> dict:
    text = path.read_text(errors="replace")
    sigs, changes = parse_vcd(text)
    scope = _scope_of(sigs, kind)
    chosen: dict[str, tuple[str, int]] = {}
    if kind == "cex":
        # the design's ports, the properties' scoreboard signals (f_*), then the design's internal state (dut.*)
        dut = next((sc for sc, _, _ in sigs.values() if sc.startswith(scope + ".")), "")
        ports = {n for sc, n, _ in sigs.values() if sc == dut}
        for ident, (sc, name, w) in sigs.items():
            if sc == scope and (name in ports or name.startswith("f_")) and not SKIP.match(name):
                chosen.setdefault(name, (ident, w))
        for ident, (sc, name, w) in sigs.items():
            if sc == dut and name not in chosen and not SKIP.match(name):
                chosen.setdefault("dut." + name, (ident, w))
    else:
        for ident, (sc, name, w) in sigs.items():
            if sc == scope and not SKIP.match(name):
                chosen.setdefault(name, (ident, w))
    by_id: dict[str, list] = {}
    for t, ident, v in changes:
        by_id.setdefault(ident, []).append((t, v.lower()))
    t_end = max((t for t, _, _ in changes), default=0)

    # cycle edges: rising edges of clk (simulation) or solver steps (formal: every 10 time units)
    edges = []
    if "clk" in chosen:
        prev = None
        for t, v in by_id.get(chosen["clk"][0], []):
            if prev == "0" and v == "1":
                edges.append(t)
            prev = v
    elif kind == "cex":
        edges = list(range(0, t_end + 1, 10))
        t_end += 10   # draw the failing step itself, not just its start

    markers, window = [], None
    if kind == "hidden" and "errors" in chosen:   # the reference test counts a mismatch: mark the first ones
        prev = 0
        for t, v in by_id.get(chosen["errors"][0], []):
            n = int(v, 2) if set(v) <= {"0", "1"} else 0
            if n > prev:
                markers.append({"t": t, "label": f"mismatch #{n}", "kind": "error"})
            prev = n
        markers = markers[:5]
        if edges:
            first = markers[0]["t"] if markers else edges[0]
            k = max(0, next((i for i, e in enumerate(edges) if e >= first), 0) - 8)
            window = (edges[k], edges[min(len(edges) - 1, k + window_cycles)])
    if kind == "cex" and edges:
        markers.append({"t": edges[-1], "label": "assertion fails", "kind": "error"})

    order = _order(list(chosen), kind)
    out = []
    lo, hi = window or (0, t_end)
    for name in order:
        ident, w = chosen[name]
        ch = by_id.get(ident, [])
        start_val = next((v for t, v in reversed(ch) if t <= lo), ch[0][1] if ch else "x")
        vals = [[lo, _fmt(start_val, w)]] + [[t, _fmt(v, w)] for t, v in ch if lo < t <= hi]
        out.append({"name": name, "width": w, "changes": vals})
    return {"kind": kind, "scope": scope, "t_start": lo, "t_end": hi,
            "edges": [e for e in edges if lo <= e <= hi], "markers": [m for m in markers if lo <= m["t"] <= hi],
            "signals": out, "pairs": kind == "hidden"}


def _order(names: list[str], kind: str) -> list[str]:
    def key(n: str):
        base = re.sub(r"_(dut|ref)$", "", n)
        group = 0 if n == "clk" else 1 if n in ("rst", "reset") else 5 if n == "errors" else \
            4 if n.startswith("dut.") else 3 if n.startswith("f_") else 2
        return (group, base, n.endswith("_ref"), n)
    return sorted(names, key=key)


def _fmt(v: str, width: int) -> str:
    if width == 1:
        return v[-1] if v else "x"
    if any(c in v for c in "xz"):
        return "x"
    return format(int(v, 2), "x")
