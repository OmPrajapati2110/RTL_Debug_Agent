# Run 20261202-233148-059518

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** Root cause was an incorrect left shift in the Gray encoding. Changed the output expression to b ^ (b >> 1). The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 367}

**Steps:** 6  **Tokens:** 15703 in / 538 out  **Cost:** $0.0018  **Elapsed:** 8.9s  **Sessions:** 1
