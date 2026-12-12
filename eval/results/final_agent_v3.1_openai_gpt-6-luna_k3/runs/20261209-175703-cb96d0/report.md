# Run 20261209-175703-cb96d0

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Corrected the extender to replicate a[7], the 8-bit sign bit, into the upper byte when sext is asserted. The testbench now reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 15252 in / 443 out  **Cost:** $0.0017  **Elapsed:** 8.4s  **Sessions:** 1
