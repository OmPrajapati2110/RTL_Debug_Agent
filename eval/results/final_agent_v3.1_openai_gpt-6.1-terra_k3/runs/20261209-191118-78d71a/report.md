# Run 20261209-191118-78d71a

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Fixed the predictor reset state and prevented taken updates from wrapping past 3. The supplied simulation passes and RTL compilation is clean; no formal properties are present.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 5  **Tokens:** 12977 in / 547 out  **Cost:** $0.0157  **Elapsed:** 15.8s  **Sessions:** 1
