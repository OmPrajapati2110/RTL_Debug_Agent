# Run 20261202-232344-d16c86

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The S3-on-0 transition incorrectly returned to S0, discarding the suffix 10 that can begin an overlapping 1011 match. Changed that transition to S2. The self-checking simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 895}

**Steps:** 6  **Tokens:** 12278 in / 637 out  **Cost:** $0.0015  **Elapsed:** 7.8s  **Sessions:** 1
