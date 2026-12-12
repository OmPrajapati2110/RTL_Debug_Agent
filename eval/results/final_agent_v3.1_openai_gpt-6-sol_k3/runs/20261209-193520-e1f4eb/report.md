# Run 20261209-193520-e1f4eb

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Corrected rise to assert when sig is high and its previous sampled value was low. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 5  **Tokens:** 13730 in / 485 out  **Cost:** $0.0323  **Elapsed:** 8.9s  **Sessions:** 1
