# Run 20261202-232001-f505d5

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case branches for sel=01 and sel=10 were reversed. Swapped the b/c assignments in rtl/mux4.v. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 5  **Tokens:** 7673 in / 395 out  **Cost:** $0.0010  **Elapsed:** 6.4s  **Sessions:** 1
