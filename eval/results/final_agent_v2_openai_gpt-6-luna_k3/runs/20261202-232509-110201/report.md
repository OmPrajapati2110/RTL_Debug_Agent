# Run 20261202-232509-110201

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** The ones-digit double-dabble correction incorrectly used > 5 rather than >= 5, so values involving a digit of 5 were mishandled. Updated the condition to >= 5, matching the tens and hundreds logic. The full 0–127 self-checking simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 5  **Tokens:** 10828 in / 640 out  **Cost:** $0.0014  **Elapsed:** 7.0s  **Sessions:** 1
