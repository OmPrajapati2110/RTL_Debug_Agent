# Run 20261209-175621-25907e

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** The subtract path in add_sub inverted b without adding the required two's-com-complement carry-in of 1, so each subtraction was one too small. Updated the adder expression to XOR b with mode and add mode. The top-level test reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 212}

**Steps:** 6  **Tokens:** 20365 in / 531 out  **Cost:** $0.0023  **Elapsed:** 9.7s  **Sessions:** 1
