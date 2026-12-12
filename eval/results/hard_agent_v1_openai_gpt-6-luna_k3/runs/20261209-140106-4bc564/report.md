# Run 20261209-140106-4bc564

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found way 3's access updated bits[1], which belongs to the other subtree. Corrected it to update bits[2], so the 2/3 subtree correctly marks way 3 as recently used. The existing PLRU unit test passed before and after; after the design change it still reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1106}

**Steps:** 5  **Tokens:** 11297 in / 772 out  **Cost:** $0.0015  **Elapsed:** 9.1s  **Sessions:** 1
