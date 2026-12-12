# Run 20261209-191102-ef257d

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Changed the counter priority to reset > load > enable. Simulation passed and formal properties were proven.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 5  **Tokens:** 17096 in / 480 out  **Cost:** $0.0195  **Elapsed:** 15.3s  **Sessions:** 1
