"""A stand-in for LM Studio's OpenAI-compatible server, for offline tests (SIMULATED model).

Serves GET /v1/models and POST /v1/chat/completions over real HTTP, and answers with the well-behaved
oracle policy from eval/oracle.py, so the whole agent runs through the real OpenAI SDK and a real socket.
"""
from __future__ import annotations

import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def start(case_id: str, workspace: Path, model_id: str = "qwen3-8b-test") -> tuple[ThreadingHTTPServer, str, list]:
    from eval.oracle import OracleModel
    oracle = OracleModel(case_id, workspace)
    requests: list[dict] = []

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, obj):
            body = json.dumps(obj).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path.rstrip("/").endswith("/v1/models"):
                self._send({"object": "list", "data": [{"id": model_id, "object": "model", "owned_by": "local"}]})
            else:
                self.send_error(404)

        def do_POST(self):
            req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            requests.append(req)
            # OpenAI wire format -> the agent's neutral format, as the oracle expects it
            names, msgs = {}, []
            for m in req["messages"]:
                if m["role"] == "assistant":
                    tcs = [{"id": t["id"], "name": t["function"]["name"],
                            "arguments": json.loads(t["function"]["arguments"])} for t in m.get("tool_calls") or []]
                    names.update({t["id"]: t["name"] for t in tcs})
                    msgs.append({"role": "assistant", "content": m.get("content") or "", "tool_calls": tcs})
                elif m["role"] == "tool":
                    msgs.append({"role": "tool", "tool_call_id": m["tool_call_id"],
                                 "name": names.get(m["tool_call_id"], ""), "content": m["content"]})
                elif m["role"] == "user":
                    msgs.append({"role": "user", "content": m["content"]})
            if not req.get("tools"):
                text, calls = "OK", []
            else:
                r = oracle.complete("", msgs, [])
                text, calls = r.text, r.tool_calls
            msg = {"role": "assistant", "content": text or None}
            if calls:
                msg["tool_calls"] = [{"id": c["id"], "type": "function",
                                      "function": {"name": c["name"], "arguments": json.dumps(c["arguments"])}}
                                     for c in calls]
            self._send({"id": "chatcmpl-local", "object": "chat.completion", "created": 0, "model": req["model"],
                        "choices": [{"index": 0, "message": msg,
                                     "finish_reason": "tool_calls" if calls else "stop"}],
                        "usage": {"prompt_tokens": 500, "completion_tokens": 50, "total_tokens": 550}})

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/v1", requests
