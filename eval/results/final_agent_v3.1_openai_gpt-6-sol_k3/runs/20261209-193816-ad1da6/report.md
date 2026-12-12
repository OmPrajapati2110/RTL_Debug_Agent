# Run 20261209-193816-ad1da6

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Fixed the predictor’s reset state (0 → 1) and prevented taken updates from wrapping state 3 to 0. The testbench now reports TEST PASSED; no formal properties are present.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 5  **Tokens:** 12140 in / 538 out  **Cost:** $0.0297  **Elapsed:** 9.1s  **Sessions:** 1
