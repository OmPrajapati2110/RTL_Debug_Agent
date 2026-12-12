# Run 20261209-190313-c941d6

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed round-robin state to track the warp actually issued rather than incrementing blindly. The existing unit test passes, a sparse-ready regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 7  **Tokens:** 26384 in / 1270 out  **Cost:** $0.0327  **Elapsed:** 25.1s  **Sessions:** 1
