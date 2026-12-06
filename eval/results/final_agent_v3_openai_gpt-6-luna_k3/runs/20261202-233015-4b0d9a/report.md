# Run 20261202-233015-4b0d9a

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** The ones digit used a strict > 5 correction threshold in the double-dabble algorithm. Changing it to >= 5 fixes the BCD conversion. The full testbench passes, and formal properties are proven.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 6  **Tokens:** 18277 in / 703 out  **Cost:** $0.0022  **Elapsed:** 9.2s  **Sessions:** 1
