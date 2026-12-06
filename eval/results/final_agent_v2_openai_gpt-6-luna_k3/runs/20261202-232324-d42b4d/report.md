# Run 20261202-232324-d42b4d

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux case statement had the select-01 and select-10 inputs reversed. Swapped those assignments in rtl/mux4.v. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 5  **Tokens:** 8429 in / 410 out  **Cost:** $0.0010  **Elapsed:** 6.0s  **Sessions:** 1
