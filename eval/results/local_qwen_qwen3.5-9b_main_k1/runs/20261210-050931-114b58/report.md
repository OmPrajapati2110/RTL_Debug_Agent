# Run 20261210-050931-114b58

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Fixed two bugs in the 2-bit saturating counter branch predictor: (1) reset value changed from 0 to 1 as per spec "Resets to 1 (weakly not-taken)"; (2) added saturation at state 3 so taken branches don't increment state beyond 3.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 623}
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 623}

**Steps:** 12  **Tokens:** 43564 in / 13704 out  **Cost:** $0.0000  **Elapsed:** 258.4s  **Sessions:** 1
