# Run 20261209-175509-67e39d

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The descending loop repeatedly overwrote the winner, leaving the lowest set request bit as the result. Changed the loop to iterate from bit 0 through bit 7, so the last assignment reports the highest set bit. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 6  **Tokens:** 15549 in / 527 out  **Cost:** $0.0018  **Elapsed:** 9.4s  **Sessions:** 1
