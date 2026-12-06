# Run 20261202-231714-3fb352

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Root cause was the ones-digit double-dabble correction using > 5 instead of >= 5. Updated rtl/bin2bcd.v to apply the required >= 5 correction consistently to each BCD digit. The full testbench reports TEST PASSED, formal properties are PROVEN, and RTL lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 17553 in / 695 out  **Cost:** $0.0021  **Elapsed:** 9.9s  **Sessions:** 1
