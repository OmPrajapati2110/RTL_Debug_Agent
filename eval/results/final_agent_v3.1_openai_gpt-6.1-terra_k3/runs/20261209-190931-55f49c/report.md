# Run 20261209-190931-55f49c

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Corrected the ones-digit double-dabble threshold from > 5 to >= 5. Exhaustive simulation passed for all 128 inputs; formal properties were proven. Inputs 5 and 15 were already correct in the original test; failures included 10 and 11.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 648}

**Steps:** 5  **Tokens:** 15756 in / 645 out  **Cost:** $0.0190  **Elapsed:** 16.0s  **Sessions:** 1
