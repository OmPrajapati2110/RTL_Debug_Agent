# Run 20261202-232823-10b552

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** The FSM's S3 transition sent x=0 to S0, losing the valid '10' suffix of a matched 1011 followed by 0. Updated S3 so x=0 transitions to S2, preserving the longest prefix suffix. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 836}

**Steps:** 6  **Tokens:** 16489 in / 696 out  **Cost:** $0.0020  **Elapsed:** 9.7s  **Sessions:** 1
