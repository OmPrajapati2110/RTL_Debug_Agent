# Run 20261209-190338-058276

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler advanced its round-robin state by one instead of recording the warp actually issued, causing repeated grants when stalled warps were skipped. Changed last to issue_id on a grant. The existing unit test passes; a sparse-ready regression fails on the original and passes on the fix; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 7  **Tokens:** 26434 in / 1339 out  **Cost:** $0.0331  **Elapsed:** 27.5s  **Sessions:** 1
