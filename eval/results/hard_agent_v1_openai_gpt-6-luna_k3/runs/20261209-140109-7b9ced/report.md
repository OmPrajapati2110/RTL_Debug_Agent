# Run 20261209-140109-7b9ced

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 access update wrote bits[1] instead of bits[2]. This left the right-subtree victim direction unchanged, allowing recently used way 3 to be selected. Corrected the leaf-bit update in rtl/plru4.v. The existing PLRU unit test passed before and after the fix; after the approved change it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 5  **Tokens:** 11309 in / 788 out  **Cost:** $0.0015  **Elapsed:** 9.5s  **Sessions:** 1
