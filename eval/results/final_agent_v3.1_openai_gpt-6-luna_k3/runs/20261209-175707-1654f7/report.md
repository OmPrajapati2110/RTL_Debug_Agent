# Run 20261209-175707-1654f7

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Root cause was replicating a[0] rather than the sign bit a[7] into the upper byte. Updated rtl/extend16.v to replicate a[7] for sign extension. Simulation reports TEST PASSED; formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 226}

**Steps:** 6  **Tokens:** 18335 in / 489 out  **Cost:** $0.0021  **Elapsed:** 9.1s  **Sessions:** 1
