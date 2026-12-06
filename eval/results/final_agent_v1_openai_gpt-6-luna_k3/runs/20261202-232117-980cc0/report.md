# Run 20261202-232117-980cc0

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The top-level test initially failed because add_sub implemented subtraction as a + ~b, omitting the two's-complement carry-in of 1. Updated rtl/add_sub.v to compute a + ~b + 1 in subtract mode. Re-ran tb/tb_acc_unit.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10731 in / 443 out  **Cost:** $0.0013  **Elapsed:** 6.6s  **Sessions:** 1
