# Run 20261209-182422-f023f1

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** blocked

**Summary:** The issue persists despite the proposed changes. The formal verification indicates a failure with a counterexample, suggesting deeper issues in the scheduling logic.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1069}

**Steps:** 12  **Tokens:** 40683 in / 1362 out  **Cost:** $0.0069  **Elapsed:** 28.7s  **Sessions:** 1
