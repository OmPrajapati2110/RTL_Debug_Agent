# Run 20261202-232719-d3773d

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The arbiter scanned starting at the last-granted requester, so a continuously requesting winner kept winning. Changed the scan to start one index after the last grant. The provided testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 5  **Tokens:** 10209 in / 580 out  **Cost:** $0.0013  **Elapsed:** 6.4s  **Sessions:** 1
