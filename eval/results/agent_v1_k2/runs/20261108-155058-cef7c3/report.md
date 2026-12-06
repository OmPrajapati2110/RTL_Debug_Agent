# Run 20261108-155058-cef7c3

**Request:** The 1011 overlapping sequence detector misses some detections. Find and fix the FSM bug.

**Status:** fixed

**Summary:** Original seq1011 detector missed overlapping occurrences because it only detected when state == S3 (after '101'). Fixed by changing output to detect = (state == S2) && x, which captures when we are in the "10" state and next input is 1. Testbench passed with no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 807}
- {"ok": true, "path": "rtl/seq1011.v", "bytes": 803}

**Steps:** 11  **Tokens:** 30104 in / 38213 out  **Cost:** $0.0000  **Elapsed:** 766.9s  **Sessions:** 1
