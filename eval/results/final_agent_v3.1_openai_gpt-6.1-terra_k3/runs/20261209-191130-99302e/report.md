# Run 20261209-191130-99302e

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Corrected reset to weakly not-taken and prevented taken updates from wrapping at state 3. Testbench passed and lint was clean; no formal properties were available.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 5  **Tokens:** 13921 in / 528 out  **Cost:** $0.0166  **Elapsed:** 12.8s  **Sessions:** 1
