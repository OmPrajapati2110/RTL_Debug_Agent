# Run 20261209-140346-43fd32

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 update wrote the wrong PLRU leaf bit: it changed bit 1 instead of bit 2, leaving the way-2/3 subtree direction stale and skewing victim choices. Updated that assignment. The unit simulation reports TEST PASSED; formal properties are PROVEN and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 20027 in / 855 out  **Cost:** $0.0024  **Elapsed:** 10.0s  **Sessions:** 1
