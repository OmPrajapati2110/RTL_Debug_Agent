# Run 20261202-232517-8522d3

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender replicated a[0] rather than the sign bit a[7], causing incorrect upper bits for signed values. Updated rtl/extend16.v to replicate a[7]. The testbench initially failed and now reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 5  **Tokens:** 8812 in / 405 out  **Cost:** $0.0011  **Elapsed:** 6.5s  **Sessions:** 1
