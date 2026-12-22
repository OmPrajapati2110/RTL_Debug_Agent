#!/usr/bin/env bash
# One-command setup of the RTL Debug Agent app on macOS or Linux, then:  bash scripts/start_app.sh
#
#   bash scripts/setup_app.sh            # Python env, checks, offline tests (~2 min)
#   FORMAL=1 bash scripts/setup_app.sh   # also download the formal tools (OSS CAD Suite, ~1 GB, no admin rights)
#
# Needed: Python 3.11+ and Icarus Verilog. Optional: formal tools (SymbiYosys), Surfer (waveform viewer),
# LM Studio (local model, offline), an OpenAI key (cloud model). Without a model the app still runs in Replay mode.
set -euo pipefail
cd "$(dirname "$0")/.."

say() { printf '\n==> %s\n' "$*"; }
PY=""
for c in python3.12 python3.13 python3.11 python3; do
  if command -v "$c" >/dev/null && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then PY="$c"; break; fi
done
if [ -z "$PY" ]; then
  echo "Python 3.11 or newer is needed. macOS: brew install python@3.12   Ubuntu: sudo apt install python3.12 python3.12-venv"
  exit 1
fi

if ! command -v iverilog >/dev/null; then
  if command -v brew >/dev/null; then say "Installing Icarus Verilog"; brew install icarus-verilog
  else echo "Icarus Verilog is needed. Ubuntu/WSL: sudo apt install iverilog   macOS: brew install icarus-verilog"; exit 1; fi
fi

say "Python environment in .venv ($($PY --version))"
[ -d .venv ] || "$PY" -m venv .venv
.venv/bin/pip install --upgrade pip -q
.venv/bin/pip install -r requirements.txt -q
[ -f .env ] || cp .env.example .env

if [ "${FORMAL:-0}" = "1" ]; then say "Formal tools"; bash scripts/setup_formal_mac.sh; fi

say "Offline tests (no key, no model)"
.venv/bin/python -m pytest -q

say "What this machine has"
.venv/bin/python - <<'EOF'
import json, shutil, urllib.request
from rtl_agent.verify import formal_available
def lmstudio():
    try:
        with urllib.request.urlopen("http://localhost:1234/v1/models", timeout=1.5) as r:
            return [m["id"] for m in json.loads(r.read())["data"]]
    except Exception:
        return []
import os
from dotenv import load_dotenv
load_dotenv(".env")
key = os.environ.get("OPENAI_API_KEY", "")
rows = [
    ("Icarus Verilog (simulation)", bool(shutil.which("iverilog")), "required"),
    ("Formal tools (SymbiYosys)", formal_available(), "optional: FORMAL=1 bash scripts/setup_app.sh"),
    ("Surfer waveform viewer", bool(shutil.which("surfer")), "optional: surfer-project.org (macOS: brew install surfer)"),
    ("Local model (LM Studio)", bool(lmstudio()), "optional: install from lmstudio.ai, load a model, start the server"),
    ("Cloud model (OpenAI key)", bool(key) and not key.startswith("sk-your"), "optional: put OPENAI_API_KEY in .env"),
]
for name, ok, hint in rows:
    print(f"  {'yes' if ok else ' no'}  {name}" + ("" if ok else f"   ({hint})"))
print("  Replay mode (recorded agent runs, real tools) always works.")
EOF
echo
echo "Done. Start the app:  bash scripts/start_app.sh   (opens http://127.0.0.1:8765)"
