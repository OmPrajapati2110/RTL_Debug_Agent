# Run 20261209-140307-9af33e

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was that the arbiter selected by round-robin priority but updated its pointer by incrementing the old pointer, not by recording the warp actually issued. Sparse ready masks could therefore desynchronize priority and cause repeated selection of a warp while another was ready. Updated `last` to `issue_id` on issue. The supplied simulation passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1143}

**Steps:** 7  **Tokens:** 24173 in / 770 out  **Cost:** $0.0028  **Elapsed:** 11.8s  **Sessions:** 1
