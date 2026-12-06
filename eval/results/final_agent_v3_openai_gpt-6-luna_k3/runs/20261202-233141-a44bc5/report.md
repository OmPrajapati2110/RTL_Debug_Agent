# Run 20261202-233141-a44bc5

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The scan began at the last-granted index, allowing that requester to win repeatedly. Changed the scan to start one index after the last grant and cover all four positions. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 6  **Tokens:** 16593 in / 635 out  **Cost:** $0.0020  **Elapsed:** 8.6s  **Sessions:** 1
