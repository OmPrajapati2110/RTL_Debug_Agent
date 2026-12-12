# Run 20261209-142018-3e8acf

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler loop's priority was reversed: it checked offset 1 last, so the last ready warp overwrote earlier candidates and could repeatedly win. Changed the search to examine offsets 1 through 4 and retain the first ready candidate, then update the pointer to the selected warp. The unit simulation reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 988}
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 988}

**Steps:** 9  **Tokens:** 39688 in / 1233 out  **Cost:** $0.0046  **Elapsed:** 17.0s  **Sessions:** 1
