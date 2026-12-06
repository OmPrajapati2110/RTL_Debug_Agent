"""Desktop app (RTL Debug Studio) API tests. They use the simulated oracle model, so no key or GPU is needed."""
import json
import shutil
import sys
import time
from pathlib import Path

import pytest

pytest.importorskip("starlette")
from starlette.testclient import TestClient  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rtl_agent.app.server import Studio, create_app  # noqa: E402
from eval.oracle import OracleModel  # noqa: E402

needs_iverilog = pytest.mark.skipif(shutil.which("iverilog") is None, reason="Icarus Verilog not installed")


@pytest.fixture()
def client(tmp_path, monkeypatch):
    studio = Studio(ROOT, token="t0k")
    studio.runs_dir = tmp_path / "runs"
    studio.ws_dir = tmp_path / "ws"
    studio.snap_dir = tmp_path / "snaps"

    def factory(provider, model, ws):
        m = OracleModel(Path(ws).name.rsplit("_", 1)[0], ROOT)
        m.ws = Path(ws)
        return m
    studio.model_factory = factory
    with TestClient(create_app(studio)) as c:
        c.headers["x-token"] = "t0k"
        yield c


def events(c, sid, want, timeout=90):
    """Poll streamed events until one of kind `want` arrives."""
    t0 = time.time()
    seen = []
    while time.time() - t0 < timeout:
        r = c.get(f"/api/events?session={sid}&after={len(seen)}&once=1")
        for line in r.text.splitlines():
            if line.startswith("data: "):
                seen.append(json.loads(line[6:]))
        if any(e["kind"] == want for e in seen):
            return seen
        time.sleep(0.2)
    raise AssertionError(f"no {want!r} event; got {[e['kind'] for e in seen]}")


def test_token_required(client):
    assert client.get("/api/info", headers={"x-token": "wrong"}).status_code == 403
    assert client.get("/api/info").status_code == 200


def test_settings_never_echo_keys(client, tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "")
    client.app.state.studio.env_path = tmp_path / ".env"
    r = client.post("/api/settings", json={"OPENAI_API_KEY": "sk-test-123", "EVIL": "x"})
    assert r.status_code == 200 and "sk-test-123" not in r.text
    assert "sk-test-123" not in client.get("/api/info").text
    assert "EVIL" not in (tmp_path / ".env").read_text()


def test_open_refuses_paths_without_rtl(client, tmp_path):
    r = client.post("/api/open", json={"path": str(tmp_path)})
    assert r.status_code == 400


def test_file_reads_stay_inside_workspace(client):
    ws = client.post("/api/open", json={"case": "c01_bcd_counter"}).json()["workspace"]
    r = client.get("/api/file", params={"ws": ws, "path": "../../../etc/passwd"})
    assert r.status_code == 400


@needs_iverilog
def test_full_run_with_approval(client):
    opened = client.post("/api/open", json={"case": "c19_sync_fifo"}).json()
    ws = opened["workspace"]
    sid = client.post("/api/run", json={"ws": ws, "case": "c19_sync_fifo", "request": opened["request"],
                                         "provider": "openai", "model": "x", "variant": "v2"}).json()["session"]
    ev = events(client, sid, "approval_request")
    req = [e for e in ev if e["kind"] == "approval_request"][0]
    assert "full" in req["diff"] and req["path"] == "rtl/fifo4.v"
    client.post("/api/respond", json={"session": sid, "approve": True})
    ev = events(client, sid, "checks")
    fin = [e for e in ev if e["kind"] == "finished"][0]
    assert fin["status"] == "fixed"
    assert [e for e in ev if e["kind"] == "checks"][0]["hidden_test"] == "PASS"
    # the live view shortens long patches for display; the written file must be complete
    written = (Path(ws) / "rtl/fifo4.v").read_text()
    assert written.rstrip().endswith("endmodule") and "..." not in written


@needs_iverilog
def test_denied_run_writes_nothing(client):
    opened = client.post("/api/open", json={"case": "c22_bin2bcd"}).json()
    ws = Path(opened["workspace"])
    before = (ws / "rtl/bin2bcd.v").read_text()
    sid = client.post("/api/run", json={"ws": str(ws), "case": "c22_bin2bcd", "request": opened["request"],
                                         "provider": "openai", "model": "x", "variant": "v2"}).json()["session"]
    events(client, sid, "approval_request")
    client.post("/api/respond", json={"session": sid, "approve": False, "note": "no"})
    ev = events(client, sid, "finished")
    assert [e for e in ev if e["kind"] == "finished"][0]["status"] == "denied"
    assert (ws / "rtl/bin2bcd.v").read_text() == before


def test_trace_listener_gets_a_copy(tmp_path):
    from rtl_agent.support import Trace
    big = {"content": "x" * 1000}

    def rude_listener(rec):
        rec["args"]["content"] = "changed"
    Trace(tmp_path / "t.jsonl", rude_listener).log("tool_call", args=big)
    assert big["content"] == "x" * 1000


@needs_iverilog
def test_wave_data_and_drivers_for_the_viewer(client):
    ws = client.post("/api/open", json={"case": "c26_valid_ready"}).json()["workspace"]
    w = client.post("/api/wave", json={"ws": ws, "testbench": "tb/tb_pipe_reg.v", "which": "current"}).json()
    assert w["ok"] and w["result"] == "FAILED" and w["unit"] == "cycle"
    names = [s["name"] for s in w["signals"]]
    assert "in_ready" in names and "clk" not in names
    d = client.get("/api/drivers", params={"ws": ws, "signal": "in_ready"}).json()["drivers"]
    assert d and d[0]["path"] == "rtl/pipe_reg.v" and "assign in_ready" in d[0]["text"]
    vcd = client.get("/api/vcd", params={"ws": ws, "testbench": "tb/tb_pipe_reg.v"})
    assert vcd.status_code == 200 and "$enddefinitions" in vcd.text


def test_testbench_must_be_under_tb(client):
    ws = client.post("/api/open", json={"case": "c26_valid_ready"}).json()["workspace"]
    r = client.post("/api/wave", json={"ws": ws, "testbench": "rtl/pipe_reg.v"})
    assert r.status_code == 400
