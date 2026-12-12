# Run 20261209-193455-18a7fb

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed S3's zero transition: after 1010, the suffix 10 must retain state S2. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 768}

**Steps:** 5  **Tokens:** 14666 in / 648 out  **Cost:** $0.0358  **Elapsed:** 10.0s  **Sessions:** 1
