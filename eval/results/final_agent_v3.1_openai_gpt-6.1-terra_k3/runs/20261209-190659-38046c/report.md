# Run 20261209-190659-38046c

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Corrected rise to detect sig high and the previous sample low; fall is unchanged. Simulation passed and formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 396}

**Steps:** 5  **Tokens:** 12239 in / 426 out  **Cost:** $0.0144  **Elapsed:** 11.2s  **Sessions:** 1
