#!/usr/bin/env bash
# Evaluate one LOCAL model (LM Studio on this machine, no internet needed) with agent v3.
#
#   MODEL=openai/gpt-oss-20b PILOT=1 bash scripts/run_local.sh     # 4 cases x 1 try: tool calls, speed, sanity
#   MODEL=openai/gpt-oss-20b bash scripts/run_local.sh             # DV hard tier (k=3) + 40 main cases (k=1)
#   MODEL=openai/gpt-oss-20b CVDP=1 bash scripts/run_local.sh      # also NVIDIA CVDP (k=1)
#
# Loads the model with a 32k context (unloading others), starts LM Studio's server, and writes
# eval/results/local_<model>_{hard_k3,main_k1,cvdp_k1}/ (pilot: pilot_local_<model>/). Safe to rerun: --resume.
set -uo pipefail
cd "$(dirname "$0")/.."
: "${MODEL:?set MODEL to an LM Studio model key, e.g. MODEL=openai/gpt-oss-20b}"
LMS="${LMS:-$HOME/.lmstudio/bin/lms}"
CTX="${CTX:-32768}"
TRIAL_TIMEOUT="${TRIAL_TIMEOUT:-1200}"
SAFE="$(echo "$MODEL" | tr '/:@' '___')"
if [ -d .venv ]; then source .venv/bin/activate; fi
if command -v caffeinate >/dev/null; then KEEP_AWAKE=(caffeinate -dimsu); else KEEP_AWAKE=(); fi
mkdir -p eval/results
LOG="eval/results/local_${SAFE}_$(date +%Y%m%d-%H%M).log"
exec > >(tee -a "$LOG") 2>&1

echo "== local model $MODEL (context $CTX)"
"$LMS" daemon up >/dev/null 2>&1 || true
"$LMS" server start >/dev/null 2>&1 || true
"$LMS" unload --all >/dev/null 2>&1 || true
"$LMS" load "$MODEL" --context-length "$CTX" --identifier "$MODEL" -y || { echo "could not load $MODEL"; exit 1; }
"$LMS" ps

run() {  # run <tag> <k> <extra args...>
  local tag="$1" k="$2"; shift 2
  echo; echo "== $tag"
  ${KEEP_AWAKE[@]+"${KEEP_AWAKE[@]}"} python -m eval.run_eval --system agent_v3 --provider lmstudio --model "$MODEL" \
      --k "$k" --workers 1 --trial-timeout "$TRIAL_TIMEOUT" --tag "$tag" --resume "$@" | grep -v "^|"
}

if [ "${PILOT:-0}" = "1" ]; then
  run "pilot_local_${SAFE}" 1 --split all --cases c19_sync_fifo,h06_rr_arbiter,d01_skid_buffer,d05_scoreboard
else
  run "local_${SAFE}_hard_k3" 3 --split hard
  run "local_${SAFE}_main_k1" 1 --split all
  if [ "${CVDP:-0}" = "1" ]; then run "local_${SAFE}_cvdp_k1" 1 --cases-dir cases_cvdp --split cvdp; fi
fi
echo; echo "Done. Log: $LOG"
