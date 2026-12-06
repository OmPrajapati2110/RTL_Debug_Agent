# Run 20261202-232015-f68dfa

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The S3 transition on input 0 incorrectly returned to S0, losing the suffix "10" that is also a valid prefix. Updated S3/0 to transition to S2, preserving overlap. The provided simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 842}

**Steps:** 6  **Tokens:** 11867 in / 601 out  **Cost:** $0.0015  **Elapsed:** 7.6s  **Sessions:** 1
