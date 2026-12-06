# Run 20261202-232805-bc2870

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case arms for sel=01 and sel=10 were reversed. Updated rtl/mux4.v to map 01→b and 10→c. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 13395 in / 457 out  **Cost:** $0.0016  **Elapsed:** 8.4s  **Sessions:** 1
