# Run 20261202-232448-9b5c07

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The failing test exposed that add_sub subtraction used a + ~b without the required +1, producing a result one too small on subtract operations and corrupting subsequent accumulator values. Updated rtl/add_sub.v to calculate a + ~b + 1 in subtraction mode. Re-ran tb/tb_acc_unit.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10407 in / 417 out  **Cost:** $0.0012  **Elapsed:** 6.9s  **Sessions:** 1
