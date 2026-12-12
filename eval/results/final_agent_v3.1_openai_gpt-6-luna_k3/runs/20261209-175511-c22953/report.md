# Run 20261209-175511-c22953

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** The edge detector assigned the falling-edge expression to both outputs, so rising transitions were missed and falling transitions asserted both outputs. Corrected rise to sig & ~prev and fall to ~sig & prev. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 6  **Tokens:** 15815 in / 510 out  **Cost:** $0.0018  **Elapsed:** 9.5s  **Sessions:** 1
