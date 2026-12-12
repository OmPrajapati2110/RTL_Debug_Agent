# Run 20261209-175809-0ec3a2

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** The predictor reset to state 0 despite its documented weakly-not-taken reset state of 1, and its 2-bit increment wrapped from 3 to 0 instead of saturating. The RTL now resets to 1 and guards increment/decrement at the saturation limits. The supplied simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 624}

**Steps:** 6  **Tokens:** 14645 in / 580 out  **Cost:** $0.0018  **Elapsed:** 8.6s  **Sessions:** 1
