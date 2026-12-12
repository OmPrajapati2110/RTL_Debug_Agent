# Run 20261209-183734-a823b6

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** PLRU update for way 3 corrected; simulation passes and formal proof holds.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1328}
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1286}

**Steps:** 14  **Tokens:** 44775 in / 2404 out  **Cost:** $0.0000  **Elapsed:** 38.4s  **Sessions:** 1
