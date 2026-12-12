# Run 20261210-002901-13a610

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The acc_unit subtraction logic was incorrect: it used two's complement addition (a + ~b) instead of direct subtraction (a - b). This caused multiple test failures where the expected results were positive values but the design produced smaller or larger numbers. The fix replaces '+' with '-' for mode 1, which now correctly matches the arithmetic operation specified in the specification.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 209}

**Steps:** 9  **Tokens:** 27917 in / 5036 out  **Cost:** $0.0000  **Elapsed:** 79.7s  **Sessions:** 1
