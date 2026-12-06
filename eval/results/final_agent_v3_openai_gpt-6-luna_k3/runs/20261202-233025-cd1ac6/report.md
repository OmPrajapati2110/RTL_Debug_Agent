# Run 20261202-233025-cd1ac6

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Corrected the extender to replicate a[7], the 8-bit sign bit, into the upper byte when sext is asserted. The testbench reports TEST PASSED, lint is clean, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 15939 in / 477 out  **Cost:** $0.0018  **Elapsed:** 8.6s  **Sessions:** 1
