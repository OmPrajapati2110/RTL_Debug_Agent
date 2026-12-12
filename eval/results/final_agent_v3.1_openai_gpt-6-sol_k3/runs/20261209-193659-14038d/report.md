# Run 20261209-193659-14038d

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Fixed the ones-digit double-dabble threshold from > 5 to >= 5 in rtl/bin2bcd.v. The exhaustive 0–127 simulation PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 5  **Tokens:** 15974 in / 669 out  **Cost:** $0.0386  **Elapsed:** 8.9s  **Sessions:** 1
