# Run 20261202-232840-f60df8

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The encoder iterated from bit 7 down to bit 0 while overwriting idx, causing the lowest set request to win. Changed the loop to iterate upward so the highest set bit remains selected. Simulation reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 5  **Tokens:** 11685 in / 512 out  **Cost:** $0.0014  **Elapsed:** 7.9s  **Sessions:** 1
