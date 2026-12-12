# Run 20261209-142050-436461

**Request:** Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is below what the performance model predicts. The PLRU block's unit test passes. Please find and fix the replacement logic.

**Status:** fixed

**Summary:** Found the way-3 update incorrectly changed next_bits[1] instead of next_bits[2], so the right-subtree victim direction remained stale after accesses to way 3. Corrected that bit assignment. The supplied simulation passes, lint is clean, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/plru4.v", "bytes": 1105}

**Steps:** 6  **Tokens:** 17016 in / 799 out  **Cost:** $0.0021  **Elapsed:** 10.6s  **Sessions:** 1
