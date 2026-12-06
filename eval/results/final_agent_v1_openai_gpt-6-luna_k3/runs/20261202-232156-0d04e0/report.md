# Run 20261202-232156-0d04e0

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** The extender replicated a[0] into the upper byte, causing incorrect sign extension. Changed it to replicate a[7], the sign bit. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 9995 in / 402 out  **Cost:** $0.0012  **Elapsed:** 7.9s  **Sessions:** 1
