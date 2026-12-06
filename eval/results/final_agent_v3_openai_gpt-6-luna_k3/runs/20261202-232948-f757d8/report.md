# Run 20261202-232948-f757d8

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Fixed subtraction in rtl/add_sub.v by adding the required +1 to the two's-complement operation. The top-level simulation reports TEST PASSED, lint succeeds, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 6  **Tokens:** 19696 in / 517 out  **Cost:** $0.0022  **Elapsed:** 8.4s  **Sessions:** 1
