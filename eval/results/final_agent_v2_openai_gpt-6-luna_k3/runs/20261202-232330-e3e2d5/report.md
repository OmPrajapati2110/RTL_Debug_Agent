# Run 20261202-232330-e3e2d5

**Request:** mux4 returns the wrong input for some select values. Fix it.

**Status:** fixed

**Summary:** The mux had the sel=01 and sel=10 mappings swapped. Updated rtl/mux4.v to map 00→a, 01→b, 10→c, and 11→d. The testbench initially failed on selects 1 and 2; after the approved change, tb/tb_mux4.v reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/mux4.v", "bytes": 281}

**Steps:** 6  **Tokens:** 10342 in / 460 out  **Cost:** $0.0013  **Elapsed:** 7.7s  **Sessions:** 1
