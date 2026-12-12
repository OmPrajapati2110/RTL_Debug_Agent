# Run 20261209-140217-7b81e9

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 update bug: it modified bits[1] instead of bits[2], leaving the 2/3 subtree direction stale and producing incorrect victim choices after accesses to way 3. Corrected that assignment. The provided PLRU unit test passed both before and after the fix; no cache-level testbench was available to directly measure the reported hit-rate behavior.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 13959 in / 786 out  **Cost:** $0.0018  **Elapsed:** 9.6s  **Sessions:** 1
