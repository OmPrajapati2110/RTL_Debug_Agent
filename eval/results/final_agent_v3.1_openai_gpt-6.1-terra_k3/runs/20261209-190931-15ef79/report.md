# Run 20261209-190931-15ef79

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Fixed the ones-digit double-dabble threshold to include 5. The exhaustive 128-input simulation passed and formal properties were proven. The original testbench showed 5 and 15 were already correct; 10 and 11 were among the failing inputs.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 20702 in / 706 out  **Cost:** $0.0242  **Elapsed:** 19.4s  **Sessions:** 1
