# Run 20261202-232149-4f8c48

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender replicated a[0] instead of the sign bit a[7], producing incorrect upper bytes for signed values. Updated the sign-extension replication to use a[7]. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 10721 in / 416 out  **Cost:** $0.0013  **Elapsed:** 6.8s  **Sessions:** 1
