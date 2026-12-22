#!/usr/bin/env bash
# Install the formal-verification tools (SymbiYosys, Yosys, Z3, Verilator...) from the free OSS CAD Suite.
# One download (~0.5-1 GB) into ~/oss-cad-suite. No admin rights needed. Works on Apple Silicon and Intel Macs, and Linux.
#
#   bash scripts/setup_formal_mac.sh
#
# The agent finds the tools in ~/oss-cad-suite/bin automatically (or set OSS_CAD_SUITE=/path/to/oss-cad-suite).
set -euo pipefail

case "$(uname -s)-$(uname -m)" in
  Darwin-arm64)  PLAT=darwin-arm64 ;;
  Darwin-x86_64) PLAT=darwin-x64 ;;
  Linux-x86_64)  PLAT=linux-x64 ;;
  Linux-aarch64) PLAT=linux-arm64 ;;
  *) echo "unsupported platform $(uname -s)-$(uname -m)"; exit 1 ;;
esac

if [ -x "$HOME/oss-cad-suite/bin/sby" ]; then
  echo "OSS CAD Suite already installed in ~/oss-cad-suite"
else
  echo "Finding the latest OSS CAD Suite release for $PLAT ..."
  MANUAL="Download oss-cad-suite-$PLAT-*.tgz from https://github.com/YosysHQ/oss-cad-suite-build/releases and unpack it into your home folder (tar -xzf <file> -C ~), then run this script again."
  if ! RELEASE=$(curl -fsSL https://api.github.com/repos/YosysHQ/oss-cad-suite-build/releases/latest); then
    echo "Could not reach GitHub to find the release (no internet, or GitHub's hourly limit for anonymous requests)."
    echo "$MANUAL"; exit 1
  fi
  if ! URL=$(printf '%s' "$RELEASE" | python3 -c "
import json, sys
d = json.load(sys.stdin)
print(next(a['browser_download_url'] for a in d['assets'] if '$PLAT' in a['name'] and a['name'].endswith('.tgz')))" 2>/dev/null); then
    echo "The latest release has no download for $PLAT."
    echo "$MANUAL"; exit 1
  fi
  echo "Downloading $URL"
  if ! curl -fL --progress-bar -o /tmp/oss-cad-suite.tgz "$URL"; then
    echo "The download failed."; echo "$MANUAL"; exit 1
  fi
  echo "Unpacking into ~/oss-cad-suite ..."
  tar -xzf /tmp/oss-cad-suite.tgz -C "$HOME"
  rm -f /tmp/oss-cad-suite.tgz
  if [ "$(uname -s)" = "Darwin" ]; then
    xattr -dr com.apple.quarantine "$HOME/oss-cad-suite" 2>/dev/null || true   # avoid macOS "unverified developer" prompts
    if [ -x "$HOME/oss-cad-suite/activate" ]; then (cd "$HOME/oss-cad-suite" && ./activate) || true; fi  # one-time macOS step from the suite's README
  fi
fi

echo "Checking the tools ..."
"$HOME/oss-cad-suite/bin/yosys" -V
"$HOME/oss-cad-suite/bin/sby" --help >/dev/null && echo "sby OK"
cd "$(dirname "$0")/.."
if [ -d .venv ]; then source .venv/bin/activate; fi
python - <<'EOF'
from pathlib import Path
from rtl_agent.verify import formal, formal_available
assert formal_available(), "formal tools still not found"
ws = Path("cases/c01_bcd_counter/workspace")
r = formal([str(ws / "rtl/bcd_counter.v")], ws / "formal/bcd_counter_props.sv")
print("formal check of the buggy BCD counter:", r["result"], "(expected FAILED)")
EOF
echo "Done. Formal proof is ready for agent v3."
