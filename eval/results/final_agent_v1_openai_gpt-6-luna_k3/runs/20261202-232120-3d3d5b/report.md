# Run 20261202-232120-3d3d5b

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Root cause was in add_sub: subtraction used a + ~b, missing the +1 carry-in required by two's-complement arithmetic. Updated the subtract expression to a + ~b + 1. The top-level testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 10721 in / 423 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
