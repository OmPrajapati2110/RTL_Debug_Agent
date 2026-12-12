# Run 20261209-142040-0c5b0f

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Root cause was the way-3 update writing next_bits[1] rather than next_bits[2], so accesses to way 3 failed to update the right-subtree PLRU direction. Corrected that bit update. The unit simulation passes, formal properties are PROVEN, and RTL lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 19613 in / 822 out  **Cost:** $0.0024  **Elapsed:** 9.4s  **Sessions:** 1
