# Run 20261202-233138-25463b

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** Root cause: the priority scan began at the last-granted index, allowing that requester to win repeatedly. Changed the scan to start one index after the last grant. The arbiter simulation reports TEST PASSED, formal properties are PROVEN, and RTL lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 6  **Tokens:** 17479 in / 682 out  **Cost:** $0.0021  **Elapsed:** 10.1s  **Sessions:** 1
