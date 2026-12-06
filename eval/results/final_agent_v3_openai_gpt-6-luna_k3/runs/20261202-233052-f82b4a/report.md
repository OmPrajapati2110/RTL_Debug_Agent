# Run 20261202-233052-f82b4a

**Request:** The mod-12 counter counts to 12 instead of wrapping after 11. Please fix it.

**Status:** fixed

**Summary:** Changed the mod-12 counter terminal comparison from 12 to 11, so it wraps to 0 on the next enabled clock after 11. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/mod12.v", "bytes": 303}

**Steps:** 6  **Tokens:** 17626 in / 553 out  **Cost:** $0.0020  **Elapsed:** 8.6s  **Sessions:** 1
