# Run 20261202-232947-12a16f

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Root cause was the subtract path in add_sub.v computing a + ~b without the required +1, yielding a result one too small for each subtraction. Added the two's-complement carry-in. The top-level test reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 6  **Tokens:** 17766 in / 502 out  **Cost:** $0.0020  **Elapsed:** 8.0s  **Sessions:** 1
