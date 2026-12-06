# Run 20261202-233101-1d6b1a

**Request:** mult4 gives wrong products when b is 8 or more. Please fix it.

**Status:** fixed

**Summary:** Root cause: the partial-product loop processed only b[2:0], omitting b[3]. Updated the loop to process all four multiplier bits. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/mult4.v", "bytes": 291}

**Steps:** 6  **Tokens:** 15203 in / 523 out  **Cost:** $0.0018  **Elapsed:** 9.1s  **Sessions:** 1
