# Run 20261209-183603-225505

**Request:** The mod-12 counter counts to 12 instead of wrapping after 11. Please fix it.

**Status:** fixed

**Summary:** The mod-12 counter was counting to 12 instead of wrapping after 11. Changed the wrap condition from 12 to 11 in the design, and the simulation now passes.

**Approved writes:**
- {"ok": true, "path": "rtl/mod12.v", "bytes": 303}

**Steps:** 9  **Tokens:** 19814 in / 393 out  **Cost:** $0.0032  **Elapsed:** 12.2s  **Sessions:** 1
