# Run 20261202-232119-cb3d32

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The top-level test initially failed because add_sub implemented subtraction as a + ~b, omitting the +1 required for two's-complement subtraction. Updated rtl/add_sub.v to add that carry-in in subtract mode. Re-ran tb/tb_acc_unit.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10727 in / 434 out  **Cost:** $0.0013  **Elapsed:** 6.5s  **Sessions:** 1
