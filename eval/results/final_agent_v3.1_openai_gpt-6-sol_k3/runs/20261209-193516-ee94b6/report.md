# Run 20261209-193516-ee94b6

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** Changed the priority encoder loop to scan low to high, so the highest set request bit wins. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 322}

**Steps:** 6  **Tokens:** 15124 in / 453 out  **Cost:** $0.0348  **Elapsed:** 9.0s  **Sessions:** 1
