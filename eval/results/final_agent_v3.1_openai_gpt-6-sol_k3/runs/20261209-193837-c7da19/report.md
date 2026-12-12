# Run 20261209-193837-c7da19

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** Corrected the Gray-code output to use b ^ (b >> 1) instead of a left shift. Simulation reports TEST PASSED; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 367}

**Steps:** 5  **Tokens:** 14247 in / 504 out  **Cost:** $0.0335  **Elapsed:** 8.5s  **Sessions:** 1
