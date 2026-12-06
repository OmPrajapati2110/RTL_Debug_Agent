#!/usr/bin/env bash
# Rebuild submission/DASHBOARD.html: the GPT-6 Luna final run as the main systems, every other model's run
# (Nemotron first version, Haiku, Sol, NVIDIA-hosted, local) in the "same agent, different AI models" table.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -d .venv ]; then source .venv/bin/activate; fi
MAIN=$(ls -d eval/results/final_*_openai_gpt-6-luna_k3 2>/dev/null || true)
[ -n "$MAIN" ] || { echo "no GPT-6 Luna final run in eval/results"; exit 1; }
OTHERS=()
for d in eval/results/*/; do
  d="${d%/}"; n="$(basename "$d")"
  [ -f "$d/trials.jsonl" ] || continue
  case "$n" in pilot*|try*|ci_*|*_oracle*|*_tamper*) continue ;; esac
  if echo "$MAIN" | grep -qx "$d"; then continue; fi
  OTHERS+=("$d")
done
python -m eval.make_dashboard $MAIN --other ${OTHERS[@]+"${OTHERS[@]}"} --out submission/DASHBOARD.html
