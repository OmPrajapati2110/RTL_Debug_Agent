# Run 20261210-012643-5d8cc6

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** The 4-bit Gray-code counter in rtl/gray_cnt4.v was generating incorrect Gray code because the output assignment used b << 1 instead of b ^ (b >> 1), causing multiple bits to change at once. The fix changed '<<' to '>>' for proper Gray code conversion. Simulation PASSED and formal proof now PROVES that only one bit changes per transition.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 390}

**Steps:** 9  **Tokens:** 30266 in / 1716 out  **Cost:** $0.0000  **Elapsed:** 29.5s  **Sessions:** 1
