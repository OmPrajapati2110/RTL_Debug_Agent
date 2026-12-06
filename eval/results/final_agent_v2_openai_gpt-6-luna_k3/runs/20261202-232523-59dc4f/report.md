# Run 20261202-232523-59dc4f

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender used a[0] instead of the sign bit a[7] for the upper byte. Updated rtl/extend16.v to replicate a[7] when sign extension is enabled. The testbench initially failed and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 10610 in / 421 out  **Cost:** $0.0013  **Elapsed:** 7.0s  **Sessions:** 1
