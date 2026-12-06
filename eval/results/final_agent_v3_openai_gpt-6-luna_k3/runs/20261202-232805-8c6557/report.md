# Run 20261202-232805-8c6557

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The 01 and 10 select cases were reversed. Updated rtl/mux4.v to map 01→b and 10→c. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 7  **Tokens:** 15553 in / 444 out  **Cost:** $0.0018  **Elapsed:** 9.9s  **Sessions:** 1
