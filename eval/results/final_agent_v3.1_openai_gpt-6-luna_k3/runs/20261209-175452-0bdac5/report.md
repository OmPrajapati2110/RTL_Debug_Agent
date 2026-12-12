# Run 20261209-175452-0bdac5

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the FSM overlap transition in S3: on input 0 it now transitions to S2, preserving the suffix 10 instead of resetting to S0. The sequence simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 845}

**Steps:** 6  **Tokens:** 17991 in / 732 out  **Cost:** $0.0022  **Elapsed:** 10.3s  **Sessions:** 1
