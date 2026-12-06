# Run 20261202-232834-e9a9f3

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The descending loop caused later assignments from lower bits to override the highest request. Changed the loop to iterate from bit 0 to bit 7, leaving the highest set bit as the result. The testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 6  **Tokens:** 15560 in / 529 out  **Cost:** $0.0018  **Elapsed:** 8.6s  **Sessions:** 1
