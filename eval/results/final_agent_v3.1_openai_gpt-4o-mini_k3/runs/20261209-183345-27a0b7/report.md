# Run 20261209-183345-27a0b7

**Request:** abs_diff gives wrong answers. Check the team notes if useful, then fix the design.

**Status:** fixed

**Summary:** The abs_diff module was incorrectly computing |a - b| by using (b - a) when a < b. The fix changes the assignment to (a >= b) ? (a - b) : (b - a).

**Approved writes:**
- {"ok": true, "path": "rtl/abs_diff.v", "bytes": 140}

**Steps:** 8  **Tokens:** 22098 in / 354 out  **Cost:** $0.0035  **Elapsed:** 11.9s  **Sessions:** 1
