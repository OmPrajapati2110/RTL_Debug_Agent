# Run 20261209-175819-3099d6

**Request:** The round-robin arbiter keeps granting the same requester; others starve. Please fix it.

**Status:** fixed

**Summary:** The search started at `last`, causing the arbiter to select the same requester repeatedly. Changed the search offsets to 1 through 4, so priority begins after the last winner and still covers all requesters. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/rr_arb4.v", "bytes": 765}

**Steps:** 6  **Tokens:** 17862 in / 712 out  **Cost:** $0.0021  **Elapsed:** 9.8s  **Sessions:** 1
