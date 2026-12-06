#!/bin/bash
# Start RTL Debug Studio on Linux. Native window needs GTK or Qt (see docs/APP.md); otherwise it opens your browser.
cd "$(dirname "$0")/.." || exit 1
if [ ! -x .venv/bin/python ]; then
  echo "First start: setting up (one time)..."
  python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt || exit 1
  .venv/bin/pip install -q pywebview 2>/dev/null || echo "(pywebview not installed: the app will open in your browser)"
fi
command -v iverilog >/dev/null || echo "Note: Icarus Verilog not found. Ubuntu/Debian: sudo apt install iverilog"
exec .venv/bin/python -m rtl_agent app "$@"
