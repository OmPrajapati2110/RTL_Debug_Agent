# Run 20261108-164948-90d6ab

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The ACC unit subtraction was incorrect due to the add_sub module using two's complement addition (a + ~b) which produced results off by 1. Fixed by changing mode 1 operation from a + ~b to direct subtraction a - b in rtl/add_sub.v.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 211}

**Steps:** 8  **Tokens:** 19408 in / 4941 out  **Cost:** $0.0000  **Elapsed:** 99.8s  **Sessions:** 1
