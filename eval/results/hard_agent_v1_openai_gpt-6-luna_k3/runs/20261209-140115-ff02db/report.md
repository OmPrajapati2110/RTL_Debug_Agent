# Run 20261209-140115-ff02db

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the replacement-state update bug: way 3 incorrectly updated bits[1] rather than bits[2]. This left the right-subtree direction stale, allowing poor victim choices after way-3 accesses. Corrected the way-3 update so bits[2] points away from way 3. The PLRU unit test reports TEST PASSED after the change, and RTL lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 5  **Tokens:** 11368 in / 810 out  **Cost:** $0.0015  **Elapsed:** 9.5s  **Sessions:** 1
