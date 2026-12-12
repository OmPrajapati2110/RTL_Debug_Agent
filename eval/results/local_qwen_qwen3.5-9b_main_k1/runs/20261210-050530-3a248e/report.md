# Run 20261210-050530-3a248e

**Request:** mult4 gives wrong products when b is 8 or more. Please fix it.

**Status:** fixed

**Summary:** The mult4 multiplier was missing bit 3 in its shift-and-add loop (i < 3 instead of i < 4), causing wrong products when b >= 8. Changed loop to i < 4. Simulation now passes, formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mult4.v", "bytes": 290}

**Steps:** 7  **Tokens:** 19441 in / 1374 out  **Cost:** $0.0000  **Elapsed:** 28.7s  **Sessions:** 1
