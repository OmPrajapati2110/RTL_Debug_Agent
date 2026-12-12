# Run 20261209-175513-dc255c

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Corrected edge_detect output equations: rise is now sig & ~prev, while fall remains ~sig & prev. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 394}

**Steps:** 6  **Tokens:** 15213 in / 465 out  **Cost:** $0.0018  **Elapsed:** 9.0s  **Sessions:** 1
