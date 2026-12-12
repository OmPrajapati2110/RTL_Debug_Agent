# Run 20261209-175652-ae8b6c

**Request:** bin2bcd shows wrong digits for some numbers (e.g. 5 and 15). Please fix it.

**Status:** fixed

**Summary:** Fixed the ones-digit double-dabble correction threshold from >5 to >=5. This corrects values at and above the boundary (including 5 and 15). The full testbench reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/bin2bcd.v", "bytes": 661}

**Steps:** 6  **Tokens:** 17951 in / 720 out  **Cost:** $0.0022  **Elapsed:** 10.0s  **Sessions:** 1
