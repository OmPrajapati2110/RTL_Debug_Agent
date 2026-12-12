# Run 20261209-190642-a8fd53

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the encoder loop to scan upward so the highest set request bit wins. Simulation PASSED, formal properties PROVEN, and lint reported no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 5  **Tokens:** 13182 in / 476 out  **Cost:** $0.0156  **Elapsed:** 12.7s  **Sessions:** 1
