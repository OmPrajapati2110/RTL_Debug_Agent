# Run 20261202-232330-e283ab

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case arms for sel=01 and sel=10 were reversed. Swapped the b/c assignments in rtl/mux4.v. The testbench simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 5  **Tokens:** 8421 in / 410 out  **Cost:** $0.0010  **Elapsed:** 6.0s  **Sessions:** 1
