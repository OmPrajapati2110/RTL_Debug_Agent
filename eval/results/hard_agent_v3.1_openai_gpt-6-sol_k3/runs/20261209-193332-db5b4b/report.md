# Run 20261209-193332-db5b4b

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Way-3 accesses incorrectly updated the way-0/1 PLRU bit, allowing recently used lines to be evicted. Corrected the update to the way-2/3 bit. Unit simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 20149 in / 801 out  **Cost:** $0.0483  **Elapsed:** 12.0s  **Sessions:** 1
