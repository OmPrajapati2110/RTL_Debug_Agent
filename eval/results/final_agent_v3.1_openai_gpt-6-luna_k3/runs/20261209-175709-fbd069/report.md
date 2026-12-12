# Run 20261209-175709-fbd069

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Corrected rtl/extend16.v to replicate a[7], the input sign bit, in the upper byte when sign extension is enabled. The testbench initially failed and now reports TEST PASSED; lint is clean and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 15440 in / 502 out  **Cost:** $0.0018  **Elapsed:** 8.5s  **Sessions:** 1
