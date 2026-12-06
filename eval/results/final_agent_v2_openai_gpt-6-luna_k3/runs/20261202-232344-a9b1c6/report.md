# Run 20261202-232344-a9b1c6

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The FSM's S3 transition discarded valid suffixes: after matching 1011, the trailing 1 is a new pattern prefix, and after 1010 the trailing 10 is a prefix. Updated the transitions to S1 for x=1 and S2 for x=0. The provided simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 838}

**Steps:** 5  **Tokens:** 9666 in / 613 out  **Cost:** $0.0013  **Elapsed:** 8.4s  **Sessions:** 1
