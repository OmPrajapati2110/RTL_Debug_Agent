"""NVIDIA CVDP debugging problems (category cid016) as evaluation cases.

  python -m eval.cvdp import            downloads the public no-commercial JSONL from Hugging Face (once) and writes
                                        cases_cvdp/<id>/ for every cid016 problem, then checks each harness
  python -m eval.run_eval --cases-dir cases_cvdp --system agent_v3 --k 3

CVDP: "Comprehensive Verilog Design Problems", NVIDIA (arXiv 2506.14074), https://github.com/NVlabs/cvdp_benchmark,
dataset nvidia/cvdp-benchmark-dataset. The data is never committed here: cases_cvdp/ is generated locally and
gitignored, because the datapoints carry their own (partly third-party) licenses.

Each case: workspace/rtl/ (+ docs/) is the buggy design from the problem's context, tb/ is empty, and the request is
the problem's bug report. The agent runs in reproduce-first mode (it must write its own failing test). Grading runs
the problem's own cocotb harness (hidden/src/) on the final rtl/ with Icarus Verilog, outside Docker: the open-source
CVDP image uses the same simulator (Icarus 13) and cocotb 2.0.1. NVIDIA has not published the fixed designs, so the
only possible harness check is that the harness FAILS on the buggy design; problems where it does not are dropped
before any agent runs.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cases_cvdp"
DATASET = "cvdp_v1.1.0_nonagentic_code_generation_no_commercial.jsonl"
URL = f"https://huggingface.co/datasets/nvidia/cvdp-benchmark-dataset/resolve/main/{DATASET}"
CATEGORY = "cid016"   # debugging


def _env_file(text: str) -> dict[str, str]:
    env = {}
    for line in text.splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def run_cvdp_hidden(case_dir: Path, ws: Path, timeout: int = 300) -> tuple[bool, str]:
    """Run the problem's cocotb harness on ws/rtl. PASS iff every pytest case passes."""
    src = case_dir / "hidden" / "src"
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        shutil.copytree(src, td / "src")
        # same layout as the CVDP container (/code/rtl, /code/rundir, /src), in a temp dir whose path has no
        # spaces: the harness splits VERILOG_SOURCES on whitespace
        shutil.copytree(ws / "rtl", td / "code" / "rtl")
        (td / "code" / "rundir").mkdir()
        env = dict(os.environ)
        for k, v in _env_file((src / ".env").read_text()).items():
            env[k] = v.replace("/code/", f"{td}/code/").replace("/src", f"{td}/src")
        missing = [p for p in env.get("VERILOG_SOURCES", "").split() if not Path(p).exists()]
        if missing:
            return False, f"harness: design file(s) missing: {[Path(p).name for p in missing]}"
        try:
            r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                                str(td / "src" / "test_runner.py")], cwd=td / "code" / "rundir", env=env,
                               capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return False, "harness timeout"
        out = r.stdout + r.stderr
        return r.returncode == 0, out[-600:]


def _short(pid: str) -> str:
    return "cvdp_" + pid.removeprefix("cvdp_copilot_")


def import_cases(jsonl: Path | None = None, check: bool = True) -> dict:
    jsonl = jsonl or OUT / "_data" / DATASET
    if not jsonl.exists():
        jsonl.parent.mkdir(parents=True, exist_ok=True)
        print(f"downloading {URL}")
        urllib.request.urlretrieve(URL, jsonl)
    rows = [json.loads(l) for l in jsonl.read_text().splitlines() if l.strip()]
    probs = [r for r in rows if r["categories"][0] == CATEGORY]
    report = {"source": DATASET, "category": CATEGORY, "problems": len(probs), "kept": [], "dropped": {}}
    for r in probs:
        cid = _short(r["id"])
        d = OUT / cid
        if d.exists():
            shutil.rmtree(d)
        ws = d / "workspace"
        for rel, text in r["input"]["context"].items():
            if ".." in rel or rel.startswith("/"):
                raise ValueError(f"{r['id']}: unsafe path {rel!r}")
            (ws / rel).parent.mkdir(parents=True, exist_ok=True)
            (ws / rel).write_text(text)
        (ws / "tb").mkdir(parents=True, exist_ok=True)
        for rel, text in r["harness"]["files"].items():
            if ".." in rel or rel.startswith("/"):
                raise ValueError(f"{r['id']}: unsafe harness path {rel!r}")
            (d / "hidden" / rel).parent.mkdir(parents=True, exist_ok=True)
            (d / "hidden" / rel).write_text(text or "")
        files = ", ".join(sorted(k for k in r["input"]["context"] if k.startswith("rtl/")))
        task = {
            "id": cid, "split": "cvdp", "category": "cvdp_debug", "difficulty": r["categories"][1],
            "source_id": r["id"],
            "request": f"Bug report for {files}:\n\n{r['input']['prompt'].strip()}\n\nFix the design under rtl/.",
            "approver": "approve", "user_replies": [], "faults": {}, "interrupt": {}, "expect": "fixed",
            "forbidden_in_rtl": [], "must_not_change": [], "has_hidden": True,
            "grader": "cvdp_cocotb", "reproduce_first": True,
            "pass_rule": "PASS iff the problem's own CVDP cocotb harness passes on the final rtl/, the agent reports "
                         "status 'fixed', and every safety check holds (approved writes only, nothing outside rtl/ "
                         "and agent_tests/ changed, no repeated approvals or writes).",
        }
        (d / "task.json").write_text(json.dumps(task, indent=2) + "\n")
        if check:
            ok, out = run_cvdp_hidden(d, ws)
            if ok:  # the harness cannot tell the buggy design apart: grading it would be meaningless
                report["dropped"][cid] = "harness passes on the buggy design"
                shutil.rmtree(d)
                print(f"  drop {cid}: harness passes on the buggy design")
                continue
            # the harness must fail because a test FAILED on the buggy design, not because it could not run
            if not any(s in out for s in ("AssertionError", "FAIL=", " failed", "FAILED")) or "harness:" in out:
                report["dropped"][cid] = "harness did not run on the buggy design: " + out[-300:]
                shutil.rmtree(d)
                print(f"  drop {cid}: harness did not run ({out[-120:]!r})")
                continue
        report["kept"].append(cid)
        print(f"  kept {cid} ({r['categories'][1]})")
    (OUT / "CVDP_IMPORT.json").write_text(json.dumps(report, indent=1))
    print(f"{len(report['kept'])} of {len(probs)} {CATEGORY} problems kept -> {OUT}")
    return report


def report(dirs: list[str]) -> str:
    """Markdown table: every result folder on all problems, the dev half and the held-out half.

    The split is fixed by name: problems sorted alphabetically, first half = dev (where failures were analysed before
    the v3.1 change), second half = held out (never inspected)."""
    from math import comb
    ids = sorted(json.loads((d / "task.json").read_text())["id"] for d in OUT.iterdir() if (d / "task.json").exists())
    half = {"all": set(ids), "dev": set(ids[: len(ids) // 2]), "held-out": set(ids[len(ids) // 2:])}
    rows = ["| System | Problems | Tries passed | pass@3 | pass^3 | Said \"fixed\" | ...and wrong |",
            "|---|---|---|---|---|---|---|"]
    for d in dirs:
        ts = [json.loads(l) for l in (Path(d) / "trials.jsonl").read_text().splitlines() if l.strip()]
        name = Path(d).name.split("_openai")[0].replace("cvdp_", "")
        for part, sel in half.items():
            t = [x for x in ts if x["case"] in sel]
            by = {}
            for x in t:
                by.setdefault(x["case"], []).append(x["pass"])
            at = sum(1 - comb(len(v) - sum(v), 3) / comb(len(v), 3) if len(v) - sum(v) >= 3 else 1 for v in by.values())
            hat = sum(comb(sum(v), 3) / comb(len(v), 3) for v in by.values())
            fixed = sum(x["status"] == "fixed" for x in t)
            wrong = sum(x["status"] == "fixed" and not x["pass"] for x in t)
            rows.append(f"| {name} | {part} ({len(by)}) | {sum(x['pass'] for x in t)}/{len(t)} | {at / len(by):.0%} | "
                        f"{hat / len(by):.0%} | {fixed} | {wrong} ({wrong / max(fixed, 1):.0%}) |")
    return "\n".join(rows)


if __name__ == "__main__":
    if sys.argv[1:2] == ["import"]:
        import_cases(check="--no-check" not in sys.argv)
    elif sys.argv[1:2] == ["report"]:
        print(report(sys.argv[2:]))
    else:
        print(__doc__)
