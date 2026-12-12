# Run 20261210-005237-62e715

**Request:** Sign extension is wrong for some negative numbers. Please fix the extender.

**Status:** fixed

**Summary:** Identified that extend16 sign-extended incorrectly by using LSB (a[0]) instead of MSB (a[7]). Fixed the RTL to replicate a[7] for sign extension. Simulation passed, formal proof confirmed all properties hold.

**Approved writes:**
- {"ok": true, "path": "rtl/extend16.v", "bytes": 160}

**Steps:** 9  **Tokens:** 25472 in / 2130 out  **Cost:** $0.0000  **Elapsed:** 34.8s  **Sessions:** 1
