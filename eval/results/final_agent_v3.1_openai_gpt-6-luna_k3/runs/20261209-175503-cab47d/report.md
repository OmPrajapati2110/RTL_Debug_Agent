# Run 20261209-175503-cab47d

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The descending scan allowed lower-index requests to overwrite higher-index matches, producing lowest-set-bit priority. Changed the scan to ascend so the highest set bit wins. Testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 403}

**Steps:** 7  **Tokens:** 19376 in / 556 out  **Cost:** $0.0022  **Elapsed:** 10.3s  **Sessions:** 1
