# Run 20261210-044628-599141

**Request:** acc_unit gives wrong results when subtracting. The top-level test fails; please fix it.

**Status:** fixed

**Summary:** Fixed add_sub.v: changed subtraction from (a + ~b) to (a + ~b + 1) for correct two's complement arithmetic. Simulation and formal verification now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/add_sub.v", "bytes": 217}

**Steps:** 7  **Tokens:** 23861 in / 2142 out  **Cost:** $0.0000  **Elapsed:** 43.5s  **Sessions:** 1
