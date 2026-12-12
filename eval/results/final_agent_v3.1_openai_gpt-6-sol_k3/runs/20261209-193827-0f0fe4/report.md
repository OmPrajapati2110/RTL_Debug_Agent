# Run 20261209-193827-0f0fe4

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The arbiter searched from the last granted requester, allowing it to win repeatedly. Changed the search to start at the next requester. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 771}

**Steps:** 6  **Tokens:** 16596 in / 625 out  **Cost:** $0.0394  **Elapsed:** 10.8s  **Sessions:** 1
