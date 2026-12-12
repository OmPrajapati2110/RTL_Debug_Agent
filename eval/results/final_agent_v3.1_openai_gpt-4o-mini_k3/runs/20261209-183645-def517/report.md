# Run 20261209-183645-def517

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** The counter incorrectly counted instead of loading when both load and en were high. The order of conditions in the always block was corrected to prioritize 'load' over 'en'. The simulation now passes and formal verification is proven.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 440}

**Steps:** 9  **Tokens:** 23507 in / 630 out  **Cost:** $0.0039  **Elapsed:** 15.6s  **Sessions:** 1
