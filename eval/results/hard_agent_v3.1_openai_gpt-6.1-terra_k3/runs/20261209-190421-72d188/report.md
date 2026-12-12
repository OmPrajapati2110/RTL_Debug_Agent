# Run 20261209-190421-72d188

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Way 3 accesses cleared the wrong PLRU subtree bit, corrupting replacement history. Corrected the bit update in rtl/plru4.v. The existing unit test and new targeted regression pass; the regression fails on the original design. Formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 25865 in / 1411 out  **Cost:** $0.0329  **Elapsed:** 25.8s  **Sessions:** 1
