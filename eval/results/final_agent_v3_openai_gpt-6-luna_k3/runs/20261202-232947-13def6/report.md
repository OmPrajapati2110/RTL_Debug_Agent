# Run 20261202-232947-13def6

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The subtract path in add_sub added ~b but omitted the +1 required for two's-complement subtraction. Added the carry-in term in subtract mode. The top-level simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 6  **Tokens:** 17943 in / 493 out  **Cost:** $0.0020  **Elapsed:** 8.3s  **Sessions:** 1
