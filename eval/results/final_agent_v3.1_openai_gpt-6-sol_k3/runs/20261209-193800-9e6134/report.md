# Run 20261209-193800-9e6134

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Changed counter priority to reset > load > enable, so simultaneous load and enable loads din. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 6  **Tokens:** 19469 in / 517 out  **Cost:** $0.0441  **Elapsed:** 10.8s  **Sessions:** 1
