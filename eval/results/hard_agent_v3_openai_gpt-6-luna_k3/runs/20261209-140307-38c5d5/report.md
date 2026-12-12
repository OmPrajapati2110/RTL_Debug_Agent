# Run 20261209-140307-38c5d5

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler's scan overwrote the selected candidate, so the last ready warp in scan order won rather than the first warp after the previous issue. State also advanced by one instead of recording the warp actually issued. Updated selection to retain the first ready candidate and update last from issue_id. Unit simulation reports TEST PASSED; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1061}

**Steps:** 7  **Tokens:** 23877 in / 742 out  **Cost:** $0.0028  **Elapsed:** 12.8s  **Sessions:** 1
