# Run 20261209-193254-bda3ca

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The scheduler advanced its round-robin state by one rather than recording the warp actually issued, allowing repeated issues when some warps were stalled. Changed it to record issue_id. The unit test passes and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 981}

**Steps:** 5  **Tokens:** 16796 in / 693 out  **Cost:** $0.0405  **Elapsed:** 11.5s  **Sessions:** 1
