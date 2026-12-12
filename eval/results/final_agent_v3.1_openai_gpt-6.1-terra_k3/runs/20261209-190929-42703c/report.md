# Run 20261209-190929-42703c

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Corrected the ones-digit double-dabble threshold from >5 to >=5. Exhaustive simulation passed and formal properties were proven. The original testbench already passed inputs 5 and 15; its first failure was 10.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 19520 in / 702 out  **Cost:** $0.0230  **Elapsed:** 16.3s  **Sessions:** 1
