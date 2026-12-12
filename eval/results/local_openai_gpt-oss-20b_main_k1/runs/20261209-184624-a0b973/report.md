# Run 20261209-184624-a0b973

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** FSM transition from S3 on x=0 corrected to preserve suffix ‘10’, enabling overlapping 1011 detection. Simulation and formal proofs now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 796}

**Steps:** 10  **Tokens:** 19560 in / 1034 out  **Cost:** $0.0000  **Elapsed:** 17.1s  **Sessions:** 1
