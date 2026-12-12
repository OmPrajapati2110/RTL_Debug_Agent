# Run 20261209-193656-f066f1

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Corrected the ones-digit double-dabble threshold from >5 to >=5. The exhaustive simulation passes for all 128 inputs, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 20070 in / 689 out  **Cost:** $0.0470  **Elapsed:** 10.9s  **Sessions:** 1
