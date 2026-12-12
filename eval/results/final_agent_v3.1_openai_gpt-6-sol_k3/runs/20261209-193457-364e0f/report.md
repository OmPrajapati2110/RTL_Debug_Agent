# Run 20261209-193457-364e0f

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition on input 0: the trailing 10 must retain the S2 prefix for overlapping detection. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 6  **Tokens:** 16289 in / 624 out  **Cost:** $0.0388  **Elapsed:** 10.2s  **Sessions:** 1
