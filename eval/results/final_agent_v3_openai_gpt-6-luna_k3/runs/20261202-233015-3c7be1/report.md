# Run 20261202-233015-3c7be1

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** The ones-digit double-dabble correction used > 5 instead of >= 5, leaving a digit of 5 uncorrected and producing invalid BCD around decimal boundaries. Updated the condition to >= 5. The complete testbench passes, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 17599 in / 726 out  **Cost:** $0.0021  **Elapsed:** 9.6s  **Sessions:** 1
