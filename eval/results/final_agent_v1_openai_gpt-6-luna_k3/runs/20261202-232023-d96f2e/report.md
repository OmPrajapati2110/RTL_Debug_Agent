# Run 20261202-232023-d96f2e

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The encoder loop scanned from bit 7 down to bit 0 while overwriting idx, causing the lowest set request bit to win. Changed the scan to run from bit 0 upward, preserving the highest set bit as the final assignment. Simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 392}

**Steps:** 5  **Tokens:** 9190 in / 471 out  **Cost:** $0.0012  **Elapsed:** 8.3s  **Sessions:** 1
