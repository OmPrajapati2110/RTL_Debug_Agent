# Run 20261209-140350-c8f5a1

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found that accesses to way 3 incorrectly updated bits[1] instead of bits[2], corrupting the PLRU victim direction in the 2/3 subtree. Corrected the way-3 update. The PLRU unit test passes, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 20011 in / 856 out  **Cost:** $0.0024  **Elapsed:** 9.7s  **Sessions:** 1
