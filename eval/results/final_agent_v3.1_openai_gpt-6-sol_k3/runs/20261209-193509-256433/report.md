# Run 20261209-193509-256433

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the encoder loop to scan low-to-high, leaving the highest asserted request as the final index. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 6  **Tokens:** 16136 in / 479 out  **Cost:** $0.0371  **Elapsed:** 9.2s  **Sessions:** 1
