# Run 20261209-175818-86d93a

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The search began at the last-granted index, allowing a continuously requesting requester to win repeatedly. Changed the search to start one index after the last grant and cover all four positions. The arbiter test reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 6  **Tokens:** 16877 in / 681 out  **Cost:** $0.0020  **Elapsed:** 9.5s  **Sessions:** 1
