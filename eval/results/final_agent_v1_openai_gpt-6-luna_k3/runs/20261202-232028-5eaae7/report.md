# Run 20261202-232028-5eaae7

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The descending loop allowed lower-index requests to overwrite higher ones. Changed the loop to iterate from bit 0 through bit 7, so the highest set bit remains the output. The supplied simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 392}

**Steps:** 5  **Tokens:** 8862 in / 418 out  **Cost:** $0.0011  **Elapsed:** 6.4s  **Sessions:** 1
