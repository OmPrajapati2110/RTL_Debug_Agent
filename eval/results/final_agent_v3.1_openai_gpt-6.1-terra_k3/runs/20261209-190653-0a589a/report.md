# Run 20261209-190653-0a589a

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the encoder loop to scan from low to high, so the highest set request wins. Simulation passed, formal properties were proven, and lint reported no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 5  **Tokens:** 13382 in / 469 out  **Cost:** $0.0157  **Elapsed:** 12.5s  **Sessions:** 1
