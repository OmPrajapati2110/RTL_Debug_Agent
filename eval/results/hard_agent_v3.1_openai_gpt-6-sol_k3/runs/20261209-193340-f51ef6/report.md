# Run 20261209-193340-f51ef6

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Fixed way-3 access updating the wrong PLRU subtree bit in rtl/plru4.v. The existing unit test passes, a new two-recent-access regression fails on the original design and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 7  **Tokens:** 26706 in / 1617 out  **Cost:** $0.0696  **Elapsed:** 17.0s  **Sessions:** 1
