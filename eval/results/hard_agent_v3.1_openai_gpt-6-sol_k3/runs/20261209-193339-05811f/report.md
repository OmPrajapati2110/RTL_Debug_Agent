# Run 20261209-193339-05811f

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Way 3 accesses updated the wrong PLRU subtree bit, occasionally making a recently accessed line eligible for eviction. Corrected the bit selection in rtl/plru4.v. Unit simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 7  **Tokens:** 22065 in / 778 out  **Cost:** $0.0519  **Elapsed:** 12.0s  **Sessions:** 1
