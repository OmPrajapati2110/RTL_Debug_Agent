# Run 20261209-140040-b19fc7

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was the round-robin pointer update: it advanced by one regardless of which ready warp was selected. With sparse ready masks, the pointer no longer tracked the actual last-issued warp, violating round-robin fairness. Updated it to capture issue_id, so the next search starts after the selected warp. The existing scheduler unit test passes after the change; that test does not exercise the reported stalled-warp mixes.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 968}

**Steps:** 6  **Tokens:** 14943 in / 688 out  **Cost:** $0.0018  **Elapsed:** 10.8s  **Sessions:** 1
