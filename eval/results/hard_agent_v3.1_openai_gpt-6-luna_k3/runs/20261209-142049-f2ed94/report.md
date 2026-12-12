# Run 20261209-142049-f2ed94

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 PLRU update incorrectly changed bit[1] and left bit[2] unchanged. Corrected it to set bit[2] away from way 3. The existing unit test passes, formal properties are PROVEN, and RTL lint is clean.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 21094 in / 846 out  **Cost:** $0.0025  **Elapsed:** 9.6s  **Sessions:** 1
