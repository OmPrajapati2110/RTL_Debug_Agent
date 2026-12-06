#!/usr/bin/env bash
# 10-minute pilot BEFORE the overnight run: checks your API key works and picks the model.
# Runs agent v3 on 4 dev cases (never the held-out ones) with each candidate model, 1 trial each.
# Cost: about $0.05-0.15 in total.
#
#   bash scripts/pilot.sh
#   MODELS="gpt-4o-mini" bash scripts/pilot.sh
set -uo pipefail
cd "$(dirname "$0")/.."
if [ -d .venv ]; then source .venv/bin/activate; fi

MODELS="${MODELS:-gpt-4o-mini gpt-6-luna}"
CASES="c01_bcd_counter,c19_sync_fifo,c22_bin2bcd,c26_valid_ready"

echo "== Pilot: agent v3 on 4 dev cases, 1 trial, models: $MODELS"
for M in $MODELS; do
  echo; echo "-- $M"
  rm -rf "eval/results/pilot_$M"
  python -m eval.run_eval --system agent_v3 --provider "${PROVIDER:-openai}" --model "$M" --k 1 --workers 4 \
      --cases "$CASES" --tag "pilot_$M" --budget 0.50 2>&1 | grep -E "PASS|FAIL|ERROR|rror|preflight" | head -12
done

echo; echo "== Pilot summary"
python - $MODELS <<'EOF'
import json, sys
from pathlib import Path
best = None
for m in sys.argv[1:]:
    f = Path(f"eval/results/pilot_{m}/trials.jsonl")
    if not f.exists():
        print(f"{m:<14} did not run (key, model name or network problem; see messages above)")
        continue
    ts = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
    errs = sum(t["status"] == "harness_error" for t in ts)
    p = sum(t["pass"] for t in ts)
    cost = sum(t["cost_usd"] for t in ts)
    secs = sum(t["elapsed_s"] for t in ts) / max(1, len(ts))
    print(f"{m:<14} passed {p}/{len(ts)}  errors {errs}  cost ${cost:.3f}  avg {secs:.0f}s per case")
    score = (p - 2 * errs, -cost)
    if errs == 0 and len(ts) == 4 and (best is None or score > best[0]):
        best = (score, m)
if best:
    print(f"\nRECOMMENDED for tonight: MODEL={best[1]} bash scripts/run_final.sh")
else:
    print("\nNo model ran cleanly. Check OPENAI_API_KEY in .env, then run the pilot again.")
EOF
