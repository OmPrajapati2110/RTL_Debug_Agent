# Run 20261209-193759-e17653

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Changed the counter’s branch order so load takes priority over enable. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 5  **Tokens:** 17874 in / 504 out  **Cost:** $0.0408  **Elapsed:** 8.2s  **Sessions:** 1
