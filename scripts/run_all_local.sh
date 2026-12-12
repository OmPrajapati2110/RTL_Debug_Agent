#!/usr/bin/env bash
# Evaluate every local model in turn (unattended, e.g. overnight), then rebuild the model comparison dashboard.
#
#   bash scripts/run_all_local.sh
#   MODELS="openai/gpt-oss-20b qwen/qwen3.5-9b" PHASES="1" bash scripts/run_all_local.sh
#
# For each model: wait until LM Studio has finished downloading it, check the memory estimate, run a 4-case pilot
# (a model that solves none of them is skipped), then phase 1 = DV hard tier (k=3) + 40 main cases (k=1). After all
# models, phase 2 = NVIDIA CVDP (k=1) for the models that passed the pilot. One model is loaded at a time.
set -uo pipefail
cd "$(dirname "$0")/.."
LMS="${LMS:-$HOME/.lmstudio/bin/lms}"
MODELS="${MODELS:-openai/gpt-oss-20b qwen/qwen3.5-9b nvidia/nemotron-3-nano qwen/qwen3-coder-30b nvidia/nemotron-3-nano-4b}"
PHASES="${PHASES:-1 2}"
WAIT_MAX_S="${WAIT_MAX_S:-14400}"
PY=.venv/bin/python
log() { echo "[$(date +%H:%M:%S)] $*"; }
safe() { echo "$1" | tr '/:@' '___'; }

downloaded() { "$LMS" ls 2>/dev/null | sed -E 's/\x1b\[[0-9;?]*[A-Za-z]//g' | awk '{print $1}' | grep -qx "$1"; }

pilot_passes() {  # number of pilot cases passed
  local f="eval/results/pilot_local_$(safe "$1")/trials.jsonl"
  [ -f "$f" ] || { echo 0; return; }
  $PY -c "import json,sys; print(sum(json.loads(l)['pass'] for l in open(sys.argv[1]) if l.strip()))" "$f"
}

OK_MODELS=""
for M in $MODELS; do
  log "== $M"
  waited=0
  until downloaded "$M"; do
    if [ "$waited" -ge "$WAIT_MAX_S" ]; then log "still not downloaded after ${WAIT_MAX_S}s: skipping $M"; continue 2; fi
    sleep 30; waited=$((waited + 30))
  done
  log "downloaded; memory estimate:"
  "$LMS" load "$M" --context-length 32768 --estimate-only 2>&1 | sed -E 's/\x1b\[[0-9;?]*[A-Za-z]//g' | grep -v "^\s*$" | tail -4
  if [[ " $PHASES " == *" 1 "* ]]; then
    MODEL="$M" PILOT=1 bash scripts/run_local.sh || { log "pilot could not run for $M: skipping"; continue; }
    P=$(pilot_passes "$M")
    log "pilot: $P of 4 passed"
    if [ "$P" = "0" ]; then log "skipping $M (pilot solved nothing)"; continue; fi
    MODEL="$M" bash scripts/run_local.sh
    $PY -m eval.compare_models
  fi
  OK_MODELS="$OK_MODELS $M"
done

if [[ " $PHASES " == *" 2 "* ]]; then
  for M in $OK_MODELS; do
    log "== CVDP: $M"
    "$LMS" unload --all >/dev/null 2>&1 || true
    "$LMS" load "$M" --context-length 32768 --identifier "$M" -y >/dev/null 2>&1 || { log "could not load $M"; continue; }
    if command -v caffeinate >/dev/null; then KA=(caffeinate -dimsu); else KA=(); fi
    ${KA[@]+"${KA[@]}"} $PY -m eval.run_eval --system agent_v3 --provider lmstudio --model "$M" --k 1 --workers 1 \
        --trial-timeout 1200 --cases-dir cases_cvdp --split cvdp --tag "local_$(safe "$M")_cvdp_k1" --resume | grep -v "^|"
    $PY -m eval.compare_models
  done
fi
"$LMS" unload --all >/dev/null 2>&1 || true
log "ALL DONE. Open submission/DASHBOARD_models.html"
