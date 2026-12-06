# Run 20261202-232519-eea1f0

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender used a[0] instead of the sign bit a[7] for the upper byte. Updated rtl/extend16.v to replicate a[7] when sign extension is enabled. The testbench failed before the change and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 5  **Tokens:** 8830 in / 417 out  **Cost:** $0.0011  **Elapsed:** 6.0s  **Sessions:** 1
