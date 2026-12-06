#!/usr/bin/env bash
# One-time setup on macOS. Run from the project folder:  bash scripts/setup_mac.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew is not installed. Install it first (one line, from https://brew.sh):"
  echo '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
  echo "Then close and reopen Terminal and run this script again."
  exit 1
fi

echo "==> Installing Python 3.12, Icarus Verilog, Git and the GitHub CLI (skips anything already installed)"
brew install python@3.12 icarus-verilog git gh

PY="$(brew --prefix)/bin/python3.12"
echo "==> Creating the virtual environment in .venv"
"$PY" -m venv .venv
.venv/bin/pip install --upgrade pip -q
.venv/bin/pip install -r requirements.txt -q

if [ ! -f .env ]; then cp .env.example .env; fi

echo "==> Running the offline tests (no API key needed)"
.venv/bin/python -m pytest -q

echo
echo "Setup done. Next:"
echo "  1. Open .env (run: open -e .env) and replace sk-your-key-here with your OpenAI API key, then save."
echo "  2. Run: bash scripts/run_first_version.sh"
