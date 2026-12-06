# Run 20261202-232840-e7344c

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Root cause: rise was incorrectly assigned the falling-edge expression, duplicating fall. Updated rise to sig & ~prev and kept fall as ~sig & prev. Simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 6  **Tokens:** 15841 in / 505 out  **Cost:** $0.0018  **Elapsed:** 8.5s  **Sessions:** 1
