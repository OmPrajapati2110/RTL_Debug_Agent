# Run 20261202-233149-99a242

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** Root cause was the Gray-code conversion using a left shift (b << 1) instead of the required right shift. Updated rtl/gray_cnt4.v to assign g = b ^ (b >> 1). The testbench reports TEST PASSED, and formal verification reports PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 367}

**Steps:** 7  **Tokens:** 19635 in / 705 out  **Cost:** $0.0023  **Elapsed:** 10.2s  **Sessions:** 1
