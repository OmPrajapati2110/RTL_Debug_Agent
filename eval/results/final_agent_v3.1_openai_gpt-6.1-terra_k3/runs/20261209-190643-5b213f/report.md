# Run 20261209-190643-5b213f

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the encoder loop to scan from low to high, so the highest set request wins. Simulation passed, formal properties proven, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 5  **Tokens:** 13197 in / 478 out  **Cost:** $0.0156  **Elapsed:** 15.3s  **Sessions:** 1
