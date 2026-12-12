# Run 20261210-043441-83eb3d

**Request:** abs_diff gives wrong answers. Check the team notes if useful, then fix the design.

**Status:** fixed

**Summary:** The abs_diff module had inverted operands in the ternary operator: (a > b) ? (b - a) : (a - b). Corrected to (a > b) ? (a - b) : (b - a). Simulation now passes with 0 errors and formal verification shows PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/abs_diff.v", "bytes": 139}

**Steps:** 10  **Tokens:** 32844 in / 2440 out  **Cost:** $0.0000  **Elapsed:** 49.5s  **Sessions:** 1
