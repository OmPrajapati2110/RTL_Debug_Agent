# Run 20261209-190957-16b594

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Fixed rtl/extend16.v to replicate the sign bit a[7] instead of a[0]. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 18683 in / 459 out  **Cost:** $0.0210  **Elapsed:** 15.7s  **Sessions:** 1
