# Run 20261209-175650-5821ba

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Changed the ones-digit double-dabble correction from >5 to >=5. The original condition failed to correct a digit of 5 before shifting, producing incorrect BCD for values including 10 and 15. The full testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 17547 in / 719 out  **Cost:** $0.0021  **Elapsed:** 9.5s  **Sessions:** 1
