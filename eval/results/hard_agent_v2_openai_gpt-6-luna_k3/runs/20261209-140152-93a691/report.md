# Run 20261209-140152-93a691

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the priority loop overwrote its result for every ready candidate, so the last matching candidate won instead of the nearest ready warp in round-robin order. Also, last advanced by a fixed increment rather than recording the issued ID. Changed the scheduler to select the first ready candidate in round-robin order and update last to issue_id. The supplied simulation reports TEST PASSED; lint is clean.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1158}

**Steps:** 5  **Tokens:** 12143 in / 744 out  **Cost:** $0.0016  **Elapsed:** 9.8s  **Sessions:** 1
