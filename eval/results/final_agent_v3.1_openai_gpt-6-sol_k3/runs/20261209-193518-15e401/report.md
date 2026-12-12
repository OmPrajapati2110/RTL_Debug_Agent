# Run 20261209-193518-15e401

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Corrected rise to assert when sig is high and its previous sampled value was low. Simulation TEST PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 6  **Tokens:** 15506 in / 462 out  **Cost:** $0.0356  **Elapsed:** 9.2s  **Sessions:** 1
