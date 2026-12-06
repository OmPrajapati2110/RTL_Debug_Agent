# Run 20261202-232014-6494a8

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The S3/input-0 FSM transition incorrectly returned to S0, discarding the suffix "10" that is also a valid prefix of 1011. Changed this transition to S2 to preserve overlap. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 922}

**Steps:** 5  **Tokens:** 9980 in / 626 out  **Cost:** $0.0013  **Elapsed:** 6.8s  **Sessions:** 1
