# Run 20261202-232842-7e5d06

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Root cause: rise was driven by the falling-edge expression, as was fall. Updated rise to sig & ~prev; fall remains ~sig & prev. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 395}

**Steps:** 6  **Tokens:** 15452 in / 478 out  **Cost:** $0.0018  **Elapsed:** 8.0s  **Sessions:** 1
