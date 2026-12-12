# Run 20261209-193458-72c0fd

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition on input 0: the suffix of 1010 is 10, so the FSM must return to S2 rather than S0. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 6  **Tokens:** 18145 in / 653 out  **Cost:** $0.0428  **Elapsed:** 11.2s  **Sessions:** 1
