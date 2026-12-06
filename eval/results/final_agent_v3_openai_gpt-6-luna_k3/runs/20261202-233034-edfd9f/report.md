# Run 20261202-233034-edfd9f

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Corrected rtl/extend16.v to replicate a[7], the actual sign bit, into the upper byte when sext is enabled. The testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 15921 in / 475 out  **Cost:** $0.0018  **Elapsed:** 8.4s  **Sessions:** 1
