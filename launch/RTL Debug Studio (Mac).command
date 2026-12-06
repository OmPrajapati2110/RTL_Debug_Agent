#!/bin/bash
# Double-click in Finder to start RTL Debug Studio. First start installs what it needs (about a minute).
# If macOS says it can't verify the developer: right-click this file > Open > Open.
cd "$(dirname "$0")/.." || exit 1
PY=$(command -v python3.12 || command -v python3)
if [ -z "$PY" ]; then echo "Python 3 is missing. Run: bash scripts/setup_mac.sh"; read -r -p "Press Return to close"; exit 1; fi
if [ ! -x .venv/bin/python ]; then
  echo "First start: setting up (one time)..."
  "$PY" -m venv .venv && .venv/bin/pip install -q --upgrade pip && .venv/bin/pip install -q -r requirements-desktop.txt || {
    echo "Setup failed. See the message above."; read -r -p "Press Return to close"; exit 1; }
fi
command -v iverilog >/dev/null || [ -x "$HOME/oss-cad-suite/bin/iverilog" ] || echo "Note: Icarus Verilog not found. Install it with: brew install icarus-verilog"
exec .venv/bin/python -m rtl_agent app
