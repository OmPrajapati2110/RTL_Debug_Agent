# Run 20261202-232154-ddfefa

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender replicated a[0] into the upper byte rather than the sign bit a[7]. Updated the sign-extension branch to replicate a[7]. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 5  **Tokens:** 8504 in / 376 out  **Cost:** $0.0010  **Elapsed:** 6.2s  **Sessions:** 1
