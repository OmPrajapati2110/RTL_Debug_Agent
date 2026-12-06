# Run 20261202-232833-0519bb

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The encoder iterated from bit 7 down to bit 0 while overwriting idx, causing the lowest asserted request to win. Changed the loop to iterate from bit 0 upward, so the highest asserted request remains the final result. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 392}

**Steps:** 6  **Tokens:** 15545 in / 541 out  **Cost:** $0.0018  **Elapsed:** 9.1s  **Sessions:** 1
