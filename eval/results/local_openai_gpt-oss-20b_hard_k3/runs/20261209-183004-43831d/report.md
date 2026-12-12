# Run 20261209-183004-43831d

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Issue scheduler advanced ‘last’ even when no warp was issued, biasing round‑robin and causing one warp to dominate during stalls. Updated the update logic so ‘last’ only advances when a warp is actually issued, preserving fairness.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1176}

**Steps:** 8  **Tokens:** 17451 in / 1725 out  **Cost:** $0.0000  **Elapsed:** 27.1s  **Sessions:** 1
