# Run 20261209-175651-ce50d6

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Fixed the ones-digit double-dabble correction threshold from > 5 to >= 5. The full testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 661}

**Steps:** 6  **Tokens:** 17880 in / 686 out  **Cost:** $0.0021  **Elapsed:** 8.7s  **Sessions:** 1
