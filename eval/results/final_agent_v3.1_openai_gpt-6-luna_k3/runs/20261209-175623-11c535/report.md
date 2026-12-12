# Run 20261209-175623-11c535

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Root cause was in add_sub: subtraction used a + ~b without adding the required two's-complement carry-in, so each subtract operation reduced the accumulator by one extra. Added +1 to the subtraction expression. The top-level simulation reports TEST PASSED, lint succeeds, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 6  **Tokens:** 18952 in / 525 out  **Cost:** $0.0022  **Elapsed:** 11.1s  **Sessions:** 1
