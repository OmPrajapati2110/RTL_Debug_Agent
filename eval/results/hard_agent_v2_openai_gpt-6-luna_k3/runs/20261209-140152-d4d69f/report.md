# Run 20261209-140152-d4d69f

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the candidate loop overwrote the selection for every ready warp, so it chose the last candidate in priority order rather than the first. Also, last advanced by one regardless of which warp issued, so it did not track the actual selection. Updated the scheduler to select the first ready candidate in round-robin order and store issue_id as last. The supplied scheduler test passes after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1066}

**Steps:** 5  **Tokens:** 12036 in / 699 out  **Cost:** $0.0016  **Elapsed:** 8.7s  **Sessions:** 1
