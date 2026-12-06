# Run 20261202-232001-5e9d7c

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The sel=01 and sel=10 arms selected c and b in reverse order. Swapped those assignments in rtl/mux4.v. Re-ran tb/tb_mux4.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 9927 in / 389 out  **Cost:** $0.0012  **Elapsed:** 7.4s  **Sessions:** 1
