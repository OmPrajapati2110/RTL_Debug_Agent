# Run 20261209-175422-e4adf2

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case statement had the 01 and 10 input assignments reversed. Swapped them so 00→a, 01→b, 10→c, and 11→d. The self-checking simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 14628 in / 530 out  **Cost:** $0.0017  **Elapsed:** 10.0s  **Sessions:** 1
