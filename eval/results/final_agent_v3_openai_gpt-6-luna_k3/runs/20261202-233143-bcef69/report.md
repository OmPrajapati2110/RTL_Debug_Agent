# Run 20261202-233143-bcef69

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** The Gray conversion used a left shift, b ^ (b << 1), rather than the required right shift. Updated it to b ^ (b >> 1). The self-checking simulation now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 367}

**Steps:** 7  **Tokens:** 19207 in / 654 out  **Cost:** $0.0022  **Elapsed:** 10.0s  **Sessions:** 1
