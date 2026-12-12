# Run 20261209-191159-a85736

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** Corrected the Gray encoder in rtl/gray_cnt4.v to shift the binary count right instead of left. Simulation passed and formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 367}

**Steps:** 6  **Tokens:** 17439 in / 513 out  **Cost:** $0.0200  **Elapsed:** 14.7s  **Sessions:** 1
