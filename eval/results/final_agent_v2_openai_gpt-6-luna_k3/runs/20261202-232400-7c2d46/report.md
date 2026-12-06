# Run 20261202-232400-7c2d46

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The rise output used the falling-edge polarity, and fall duplicated that same expression. Updated rise to sig & ~prev and fall to ~sig & prev. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 5  **Tokens:** 9019 in / 433 out  **Cost:** $0.0011  **Elapsed:** 6.1s  **Sessions:** 1
