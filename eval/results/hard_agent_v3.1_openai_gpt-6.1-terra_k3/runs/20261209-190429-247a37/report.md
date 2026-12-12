# Run 20261209-190429-247a37

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Way 3 accesses incorrectly cleared the ways 0/1 subtree bit, losing recency information. Corrected the update to clear the ways 2/3 subtree bit. The existing unit test passes, formal properties are PROVEN, and lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 20678 in / 852 out  **Cost:** $0.0249  **Elapsed:** 19.5s  **Sessions:** 1
