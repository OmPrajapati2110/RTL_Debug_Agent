"""Sanity-check every case: the bug is real and every check can tell buggy from fixed.

  python cases/check_cases.py            (needs iverilog; formal columns need sby + yosys + z3)
  python cases/check_cases.py d01_skid_buffer d02_credit_flow     (only these cases; summary file not written)

For each case with a golden design:  visible tb  golden PASS / buggy FAIL (PASS / PASS for escaped bugs),
hidden reference test golden OK / buggy FAIL, formal properties golden PROVEN / buggy FAILED.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import build_cases as B  # noqa: E402
from eval.grader import run_hidden  # noqa: E402
from rtl_agent import verify  # noqa: E402


def main(only: list[str]) -> int:
    bad = 0
    rows = []
    for c in B.CASES:
        if only and c["id"] not in only:
            continue
        d = HERE / c["id"]
        if not c.get("golden"):
            rows.append((c["id"], "-", "-", "-"))
            continue
        with tempfile.TemporaryDirectory() as td:
            fixed = Path(td) / "fixed"
            shutil.copytree(d / "workspace", fixed)
            for p, t in c["golden"].items():
                (fixed / p).write_text(t.lstrip("\n"))
            buggy = d / "workspace"
            src = lambda ws: sorted(str(p) for p in (ws / "rtl").rglob("*.v"))
            tbs = sorted((buggy / "tb").glob("*.v"))
            vis = (verify.run_tb(src(fixed), fixed / "tb" / tbs[0].name, fixed),
                   verify.run_tb(src(buggy), tbs[0], buggy))
            hid = (run_hidden(d, fixed)[0], run_hidden(d, buggy)[0])
            props = sorted((buggy / "formal").glob("*.sv"))
            if props and verify.formal_available():
                fo = (verify.formal(src(fixed), props[0])["result"], verify.formal(src(buggy), props[0])["result"])
            else:
                fo = ("n/a", "n/a")
        # escaped-bug cases (split "hard"): the visible tb has a coverage hole and passes on both designs
        ok_vis = vis == (("PASSED", "PASSED") if c.get("tb_misses_bug") else ("PASSED", "FAILED"))
        ok_hid = hid == (True, False)
        ok_fo = fo in (("PROVEN", "FAILED"), ("n/a", "n/a"))
        if not (ok_vis and ok_hid and ok_fo):
            bad += 1
        rows.append((c["id"], f"{vis[0]}/{vis[1]}" + ("" if ok_vis else " !!"),
                     f"{hid[0]}/{hid[1]}" + ("" if ok_hid else " !!"), f"{fo[0]}/{fo[1]}" + ("" if ok_fo else " !!")))
    print(f"{'case':<28} {'visible tb fixed/buggy':<24} {'hidden fixed/buggy':<20} formal fixed/buggy")
    for r in rows:
        print(f"{r[0]:<28} {r[1]:<24} {r[2]:<20} {r[3]}")
    n = len(B.CASES)
    splits = {s: sum(c["split"] == s for c in B.CASES) for s in ("dev", "heldout", "hard")}
    print(f"\n{n} cases ({splits['dev']} dev, {splits['heldout']} held out, {splits['hard']} hard); problems: {bad}")
    if not only:
        (HERE / "CASES_CHECK.json").write_text(json.dumps({"cases": n, "problems": bad, "rows": rows}, indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
