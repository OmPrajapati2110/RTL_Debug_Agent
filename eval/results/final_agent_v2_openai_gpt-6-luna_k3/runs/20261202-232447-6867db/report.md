# Run 20261202-232447-6867db

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The subtract path omitted the +1 required for two's-complement subtraction, computing a + ~b instead of a - b. Updated rtl/add_sub.v to add that carry-in. The top-level testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10731 in / 424 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
