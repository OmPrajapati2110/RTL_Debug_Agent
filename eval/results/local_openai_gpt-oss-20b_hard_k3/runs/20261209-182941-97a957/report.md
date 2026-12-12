# Run 20261209-182941-97a957

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Corrected round‑robin pointer update: last now set to the actually issued warp instead of simply incrementing. All simulation and formal checks pass.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1011}

**Steps:** 10  **Tokens:** 24447 in / 1424 out  **Cost:** $0.0000  **Elapsed:** 22.8s  **Sessions:** 1
