# Run 20261202-232509-2a449c

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** The ones-digit double-dabble correction used >5 instead of >=5, so a digit equal to five was not corrected before shifting. Changed that condition to >=5. The full 0–127 testbench now reports TEST PASSED, and RTL lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 5  **Tokens:** 10917 in / 670 out  **Cost:** $0.0014  **Elapsed:** 8.1s  **Sessions:** 1
