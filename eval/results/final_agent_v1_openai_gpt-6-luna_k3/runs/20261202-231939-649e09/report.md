# Run 20261202-231939-649e09

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case arms for sel=01 and sel=10 selected c and b in reverse. Swapped them to implement the expected a,b,c,d mapping; tb/tb_mux4.v now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 5  **Tokens:** 8437 in / 420 out  **Cost:** $0.0011  **Elapsed:** 21.9s  **Sessions:** 1
