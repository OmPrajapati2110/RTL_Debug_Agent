# Run 20261209-193657-f6fff7

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Corrected the double-dabble ones-digit threshold from >5 to >=5. The exhaustive 0–127 simulation passes, and formal properties are proven.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 5  **Tokens:** 15980 in / 663 out  **Cost:** $0.0386  **Elapsed:** 8.8s  **Sessions:** 1
