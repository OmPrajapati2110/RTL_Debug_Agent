#!/usr/bin/env bash
# Agent v3.1 with other OpenAI models on all three benchmarks (k=3), for the model comparison dashboard.
#   bash scripts/run_cloud_models.sh
#   MODELS="gpt-6-sol" bash scripts/run_cloud_models.sh
# Each run has its own spending cap (USD); finished trials are kept (--resume).
set -uo pipefail
cd "$(dirname "$0")/.."
MODELS="${MODELS:-gpt-4o-mini gpt-6.1-terra gpt-6-sol}"
PY=.venv/bin/python
cap() {  # cap <model> <bench>: USD for one benchmark run
  case "$1" in gpt-6-sol) case "$2" in hard) echo 3;; *) echo 9;; esac;;
               gpt-6.1-terra) case "$2" in hard) echo 1.5;; *) echo 5;; esac;;
               *) echo 1;; esac
}
for M in $MODELS; do
  for B in hard main cvdp; do
    case "$B" in hard) ARGS=(--split hard); TAG="hard";; main) ARGS=(--split all); TAG="final";;
                 cvdp) ARGS=(--cases-dir cases_cvdp --split cvdp); TAG="cvdp";; esac
    echo "[$(date +%H:%M:%S)] == $M $B (cap \$$(cap "$M" "$B"))"
    caffeinate -dimsu $PY -m eval.run_eval --system agent_v3 --provider openai --model "$M" --k 3 --workers 4 \
        --trial-timeout 900 --resume --budget "$(cap "$M" "$B")" "${ARGS[@]}" \
        --tag "${TAG}_agent_v3.1_openai_${M}_k3" | grep -E "^\s+\[|Total cost|Claimed|^\| overall"
  done
  $PY -m eval.compare_models
done
echo "[$(date +%H:%M:%S)] ALL CLOUD MODELS DONE"
