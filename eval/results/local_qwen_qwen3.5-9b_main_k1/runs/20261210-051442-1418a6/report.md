# Run 20261210-051442-1418a6

**Request:** The Gray-code counter changes more than one bit at a time. Fix the design.

**Status:** fixed

**Summary:** The Gray-code counter was incorrectly computing the Gray code as b ^ (b << 1) instead of b ^ (b >> 1). The fix changes the shift direction from left to right. Simulation now passes and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_cnt4.v", "bytes": 366}

**Steps:** 10  **Tokens:** 32290 in / 3341 out  **Cost:** $0.0000  **Elapsed:** 65.8s  **Sessions:** 1
