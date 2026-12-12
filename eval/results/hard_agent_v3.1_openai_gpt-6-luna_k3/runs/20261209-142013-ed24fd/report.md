# Run 20261209-142013-ed24fd

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler advanced its priority pointer by one warp regardless of which warp actually issued. With stalled/intermittently ready warps, the pointer drifted from the issued warp and could repeatedly select a favored warp. Updated the sequential state to record issue_id on each valid issue. The unit simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 6  **Tokens:** 18908 in / 725 out  **Cost:** $0.0023  **Elapsed:** 11.4s  **Sessions:** 1
