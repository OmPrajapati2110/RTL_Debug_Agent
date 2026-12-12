# Run 20261209-193508-67b79a

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the encoder loop to scan upward so the highest set request bit wins. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 6  **Tokens:** 16149 in / 486 out  **Cost:** $0.0372  **Elapsed:** 12.0s  **Sessions:** 1
