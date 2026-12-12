# Run 20261209-175740-9541cc

**Request:** mult4 gives wrong products when b is 8 or more. Please fix it.

**Status:** fixed

**Summary:** The multiplier loop omitted b[3], so contributions from the high bit were missing. Changed the loop bound from 3 to 4. The self-checking simulation reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/mult4.v", "bytes": 291}

**Steps:** 6  **Tokens:** 15674 in / 538 out  **Cost:** $0.0018  **Elapsed:** 9.4s  **Sessions:** 1
