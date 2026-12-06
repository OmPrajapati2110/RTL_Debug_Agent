# Run 20261108-165128-90ce6b

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The acc_unit test was failing on subtraction operations due to incorrect two's complement implementation in add_sub module. Fixed by modifying y = a + ~b to y = a + ~b + 1 for mode==1, which now correctly computes a - b.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 214}

**Steps:** 9  **Tokens:** 22319 in / 4721 out  **Cost:** $0.0000  **Elapsed:** 95.3s  **Sessions:** 1
