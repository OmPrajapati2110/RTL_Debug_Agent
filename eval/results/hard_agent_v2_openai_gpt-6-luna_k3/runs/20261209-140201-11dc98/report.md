# Run 20261209-140201-11dc98

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the scheduler's priority scan overwrote earlier matches, selecting the lowest-priority ready warp, and its pointer advanced independently of the actual issued warp. Changed selection to retain the first ready candidate in round-robin order and update `last` to `issue_id`. The provided unit test passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1189}

**Steps:** 5  **Tokens:** 12122 in / 719 out  **Cost:** $0.0016  **Elapsed:** 8.7s  **Sessions:** 1
