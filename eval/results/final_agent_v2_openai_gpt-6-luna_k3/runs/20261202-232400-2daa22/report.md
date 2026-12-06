# Run 20261202-232400-2daa22

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The rising-edge output incorrectly used the falling-edge expression, and fall had the same expression. Updated rise to sig & ~prev while preserving fall as ~sig & prev. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 5  **Tokens:** 9031 in / 436 out  **Cost:** $0.0011  **Elapsed:** 6.4s  **Sessions:** 1
