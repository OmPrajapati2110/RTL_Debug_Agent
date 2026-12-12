# Run 20261209-193811-a777dd

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Fixed reset to weakly not-taken (state 1) and prevented taken updates from wrapping state 3 to 0. Testbench reports TEST PASSED; no formal properties are available.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 6  **Tokens:** 15039 in / 537 out  **Cost:** $0.0354  **Elapsed:** 10.3s  **Sessions:** 1
