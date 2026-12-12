# Run 20261209-193305-474c19

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler advanced its round-robin pointer by one instead of recording the warp actually issued. With stalled warps, this could repeatedly favor the same ready warp. Changed it to record issue_id. The unit test and new stalled-warp regression pass; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 6  **Tokens:** 22920 in / 1374 out  **Cost:** $0.0596  **Elapsed:** 16.9s  **Sessions:** 1
