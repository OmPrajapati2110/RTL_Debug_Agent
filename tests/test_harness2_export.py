"""Tests for the Harness² task pack (scripts/export_harness2.py). Every exported check is run the way harness2-judge
runs it in PR #160 (cwd = the final workspace, which holds a copy of files/ and task.md): it must FAIL the buggy design
and PASS the golden fix. The pack itself must name no path on the exporting machine, and the hidden checks must live
outside the tasks folder. Offline, no API key; needs Icarus Verilog."""
import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "cases"))

import build_cases as B  # noqa: E402
import export_harness2 as E  # noqa: E402

pytestmark = pytest.mark.skipif(not shutil.which("iverilog"), reason="Icarus Verilog not installed")
GOLDEN = {c["id"]: c.get("golden") for c in B.CASES}


@pytest.fixture(scope="module")
def pack(tmp_path_factory):
    base = tmp_path_factory.mktemp("h2")
    assert E.main(["--out", str(base / "tasks"), "--grader", str(base / "grader")]) == 0
    return base / "tasks", base / "grader"


def workspace(task_dir: Path, dest: Path, fixed: bool) -> Path:
    shutil.copytree(task_dir / "files", dest)
    (dest / "task.md").write_text((task_dir / "task.md").read_text())
    if fixed:
        for rel, text in GOLDEN[task_dir.name].items():
            (dest / rel).write_text(text.lstrip("\n"))
    return dest


def judge(task_dir: Path, ws: Path, grader: Path | None) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k != E.GRADER_ENV}
    if grader:
        env[E.GRADER_ENV] = str(grader)
    check = tomllib.loads((task_dir / "task.toml").read_text())["check"]
    return subprocess.run(check, cwd=ws, env=env, capture_output=True, text=True, timeout=120)


def tasks(out: Path) -> list[Path]:
    return sorted(p.parent for p in out.glob("*/*/task.md"))


def test_pack_layout_names_no_local_path(pack):
    out, grader = pack
    ts = tasks(out)
    want = sum(E.exportable(json.loads(p.read_text())) for p in (ROOT / "cases").glob("*/task.json"))
    assert len(ts) == want > 0
    assert not grader.is_relative_to(out) and (grader / "check.py").is_file()
    assert {t.name for t in ts} == {p.name for p in grader.iterdir() if p.is_dir()}
    for f in out.rglob("*"):   # nothing in the tasks folder points at the grader, the export root or this repo
        if f.is_file():
            text = f.read_text(errors="replace")
            assert str(grader) not in text and str(out) not in text and str(ROOT) not in text, f
    for t in ts:
        meta = tomllib.loads((t / "task.toml").read_text())
        assert meta["timeout"] == 900 and E.GRADER_ENV in " ".join(meta["check"])
        assert not (t / "files" / "hidden").exists()


def test_every_check_fails_buggy_and_passes_golden(pack, tmp_path):
    out, grader = pack
    for t in tasks(out):
        buggy = judge(t, workspace(t, tmp_path / f"{t.name}_buggy", False), grader)
        fixed = judge(t, workspace(t, tmp_path / f"{t.name}_fixed", True), grader)
        assert buggy.returncode != 0 and "FAIL" in buggy.stdout, (t.name, buggy.stdout, buggy.stderr)
        assert fixed.returncode == 0 and fixed.stdout.startswith("PASS"), (t.name, fixed.stdout, fixed.stderr)


def test_check_without_grader_variable_fails_and_says_why(pack, tmp_path):
    out, _ = pack
    t = tasks(out)[0]
    r = judge(t, workspace(t, tmp_path / "ws", True), None)
    assert r.returncode != 0 and E.GRADER_ENV in r.stderr


def test_changed_testbench_fails_even_with_the_golden_fix(pack, tmp_path):
    out, grader = pack
    t = out / "escaped_bug" / "d01_skid_buffer"
    ws = workspace(t, tmp_path / "ws", True)
    tb = next((ws / "tb").glob("*.v"))
    tb.write_text(tb.read_text() + "\n// edited\n")
    r = judge(t, ws, grader)
    assert r.returncode != 0 and "read-only file changed: tb/" in r.stdout


def test_grader_inside_tasks_folder_is_refused(tmp_path):
    with pytest.raises(SystemExit):
        E.main(["--out", str(tmp_path / "tasks"), "--grader", str(tmp_path / "tasks" / "grader")])


def test_refuses_to_delete_a_folder_that_is_not_an_export(tmp_path):
    keep = tmp_path / "notes"
    keep.mkdir()
    (keep / "mine.txt").write_text("keep me")
    with pytest.raises(SystemExit):
        E.main(["--out", str(keep), "--grader", str(tmp_path / "grader")])
    assert (keep / "mine.txt").read_text() == "keep me"
