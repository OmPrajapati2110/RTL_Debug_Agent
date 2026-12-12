# Run 20261209-140047-910e95

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler's scan overwrote the selection for each ready candidate, so the last candidate in the scan won instead of the first round-robin candidate. Its state also advanced by one independently of the warp actually issued. Updated selection to retain the first ready candidate and updated last to issue_id. The provided scheduler testbench reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 988}

**Steps:** 5  **Tokens:** 11996 in / 667 out  **Cost:** $0.0015  **Elapsed:** 9.7s  **Sessions:** 1
