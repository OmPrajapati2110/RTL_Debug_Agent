# Run 20261209-193712-4ff64a

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Changed sign extension to replicate a[7] rather than a[0] in rtl/extend16.v. Simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 7  **Tokens:** 20328 in / 501 out  **Cost:** $0.0457  **Elapsed:** 10.8s  **Sessions:** 1
