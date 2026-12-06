# Run 20261202-232448-f3be34

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The top-level simulation initially failed because add_sub performed subtraction as a + ~b, omitting the +1 required for two's-complement subtraction. Updated rtl/add_sub.v to add the carry-in in subtract mode. Re-ran tb/tb_acc_unit.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10747 in / 446 out  **Cost:** $0.0013  **Elapsed:** 5.8s  **Sessions:** 1
