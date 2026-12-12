# Run 20261209-190313-dbf33c

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler advanced its round-robin pointer rather than recording the warp actually issued, causing repeated grants when stalled warps were skipped. Updated last to issue_id. The unit test passes, the new sparse-ready regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 7  **Tokens:** 26482 in / 1346 out  **Cost:** $0.0332  **Elapsed:** 26.8s  **Sessions:** 1
