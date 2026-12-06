# Run 20261202-232345-1b8b41

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The S3 transition for x=0 incorrectly returned to S0, discarding the suffix "10" that can begin another overlapping 1011 match. Changed it to transition to S2. The original test failed before the change and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 842}

**Steps:** 5  **Tokens:** 9984 in / 632 out  **Cost:** $0.0013  **Elapsed:** 7.4s  **Sessions:** 1
