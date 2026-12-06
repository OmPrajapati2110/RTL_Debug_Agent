# Run 20261202-232032-d51187

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The design drove both rise and fall with the falling-edge expression. Updated rise to sig & ~prev while retaining fall as ~sig & prev. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 395}

**Steps:** 6  **Tokens:** 10608 in / 392 out  **Cost:** $0.0013  **Elapsed:** 6.7s  **Sessions:** 1
