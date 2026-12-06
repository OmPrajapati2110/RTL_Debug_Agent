# Run 20261202-232027-d32963

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The encoder iterated from bit 7 down to bit 0 while overwriting idx, causing the lowest set request to win. Changed the loop to iterate from bit 0 upward, preserving the highest set bit as the final assignment. The supplied testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 392}

**Steps:** 5  **Tokens:** 9190 in / 474 out  **Cost:** $0.0012  **Elapsed:** 8.0s  **Sessions:** 1
