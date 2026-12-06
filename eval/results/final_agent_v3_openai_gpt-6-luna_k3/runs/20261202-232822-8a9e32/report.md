# Run 20261202-232822-8a9e32

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Fixed the S3 transition: after detecting 1011, the FSM now retains the longest suffix that is also a prefix (S1 for input 1, S2 for input 0), so overlapping matches are not missed. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 908}

**Steps:** 6  **Tokens:** 17644 in / 743 out  **Cost:** $0.0021  **Elapsed:** 10.2s  **Sessions:** 1
