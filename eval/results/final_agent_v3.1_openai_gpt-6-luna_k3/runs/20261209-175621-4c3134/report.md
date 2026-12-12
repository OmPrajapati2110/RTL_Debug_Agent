# Run 20261209-175621-4c3134

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The subtract path in add_sub computed a + ~b but omitted the +1 required for two's-complement subtraction. Updated the subtraction expression to include the carry-in. The top-level testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 6  **Tokens:** 17927 in / 505 out  **Cost:** $0.0020  **Elapsed:** 9.1s  **Sessions:** 1
