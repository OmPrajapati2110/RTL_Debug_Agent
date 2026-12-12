# Run 20261209-140223-50541d

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 access update wrote bits[1] instead of bits[2], leaving the right-subtree direction stale. Corrected that assignment in rtl/plru4.v. The PLRU unit test passed before the change and passes after it; the existing test checks that the accessed way is not immediately selected, but does not catch this particular stale-bit case.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 13536 in / 749 out  **Cost:** $0.0017  **Elapsed:** 9.7s  **Sessions:** 1
