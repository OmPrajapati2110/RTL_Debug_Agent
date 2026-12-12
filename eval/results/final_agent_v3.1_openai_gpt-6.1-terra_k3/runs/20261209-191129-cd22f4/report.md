# Run 20261209-191129-cd22f4

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Corrected reset to weakly not-taken and prevented taken updates from wrapping at the upper saturation limit. Testbench PASSED and lint reported no errors; no formal properties are present.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 5  **Tokens:** 12034 in / 534 out  **Cost:** $0.0147  **Elapsed:** 12.9s  **Sessions:** 1
