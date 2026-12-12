# Run 20261209-191103-faed92

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Changed counter priority to reset > load > enable. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 5  **Tokens:** 15783 in / 459 out  **Cost:** $0.0181  **Elapsed:** 13.3s  **Sessions:** 1
