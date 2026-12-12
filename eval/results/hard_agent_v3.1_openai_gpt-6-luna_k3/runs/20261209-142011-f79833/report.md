# Run 20261209-142011-f79833

**Request:** The performance team reports that with some mixes of stalled warps, one warp issues far more often than the others, sometimes several times in a row while other warps are ready. The scheduler's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the scheduler selected by round-robin priority but advanced its pointer by one from the old pointer instead of recording the warp actually issued. With stalled intervening warps, the pointer therefore did not track service and could allow repeated issues while another warp was ready. Updated last to issue_id. The existing unit simulation reports TEST PASSED, and formal properties report PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/warp_sched.v", "bytes": 1160}

**Steps:** 7  **Tokens:** 23985 in / 779 out  **Cost:** $0.0028  **Elapsed:** 11.7s  **Sessions:** 1
