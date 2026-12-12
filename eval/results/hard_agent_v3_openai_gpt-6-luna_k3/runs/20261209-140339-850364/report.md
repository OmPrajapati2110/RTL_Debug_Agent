# Run 20261209-140339-850364

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 update bug: it changed bits[1] (the selector for ways 0/1) rather than bits[2] (the selector for ways 2/3). Corrected that one assignment. The PLRU testbench reports TEST PASSED, formal properties are PROVEN, and RTL lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 21098 in / 859 out  **Cost:** $0.0025  **Elapsed:** 11.9s  **Sessions:** 1
