# Run 20261210-045027-f5a22a

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** The Double Dabble algorithm in bin2bcd.v had a typo on line 13: it used '>' instead of '>=' when checking if a BCD digit needed the +3 adjustment. This caused incorrect BCD output for values where any digit equals 5 (e.g., 5, 15, 45, 50-59). The fix changes the comparison to '>=', which is the correct condition. After the fix, simulation passes for all 128 test vectors and formal proof shows PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 644}

**Steps:** 10  **Tokens:** 45039 in / 22157 out  **Cost:** $0.0000  **Elapsed:** 415.0s  **Sessions:** 1
