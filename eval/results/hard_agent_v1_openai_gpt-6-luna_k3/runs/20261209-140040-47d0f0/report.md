# Run 20261209-140040-47d0f0

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the scheduler's descending loop overwrote the selected candidate for each ready warp, effectively favoring the last match rather than the next warp in round-robin order. Its pointer also advanced by one regardless of which warp issued. Updated selection to take the first ready candidate in round-robin order and set the pointer to the warp actually issued. The provided unit test reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1153}

**Steps:** 5  **Tokens:** 12072 in / 719 out  **Cost:** $0.0016  **Elapsed:** 11.5s  **Sessions:** 1
