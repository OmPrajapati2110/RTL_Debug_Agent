# Run 20261209-190833-a26c39

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Fixed the missing two's-complement carry-in in rtl/add_sub.v. The top-level simulation passed, formal properties were proven, and lint reported no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 218}

**Steps:** 5  **Tokens:** 16781 in / 448 out  **Cost:** $0.0190  **Elapsed:** 12.6s  **Sessions:** 1
