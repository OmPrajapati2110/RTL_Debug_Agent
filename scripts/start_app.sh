#!/usr/bin/env bash
# Start the RTL Debug Agent app: http://127.0.0.1:8765 (runs on this machine only).  Ctrl+C to stop.
#   bash scripts/start_app.sh            PORT=9000 bash scripts/start_app.sh
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d .venv ] || { echo "Run bash scripts/setup_app.sh first"; exit 1; }
exec .venv/bin/python -m rtl_agent ui --port "${PORT:-8765}"
