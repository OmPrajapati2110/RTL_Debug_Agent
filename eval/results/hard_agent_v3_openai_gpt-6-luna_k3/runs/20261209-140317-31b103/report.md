# Run 20261209-140317-31b103

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: priority selection was round-robin, but the state update incremented last by one rather than storing the warp actually granted. With sparse ready masks, scheduler priority became misaligned with the previous grant. Updated last to issue_id on a valid issue. Unit simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1047}

**Steps:** 7  **Tokens:** 24645 in / 779 out  **Cost:** $0.0029  **Elapsed:** 13.4s  **Sessions:** 1
