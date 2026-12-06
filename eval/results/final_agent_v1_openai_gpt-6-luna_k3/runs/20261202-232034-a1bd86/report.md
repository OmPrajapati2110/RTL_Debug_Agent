# Run 20261202-232034-a1bd86

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The rise output was incorrectly assigned the falling-edge expression, so rising transitions were missed and falling transitions asserted both outputs. Updated rise to sig & ~prev while preserving fall as ~sig & prev. The testbench reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 5  **Tokens:** 9031 in / 444 out  **Cost:** $0.0011  **Elapsed:** 6.7s  **Sessions:** 1
