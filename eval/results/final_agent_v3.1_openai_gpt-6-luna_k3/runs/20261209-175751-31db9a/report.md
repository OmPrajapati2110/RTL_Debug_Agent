# Run 20261209-175751-31db9a

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Root cause was incorrect conditional priority: en was evaluated before load, so simultaneous load/en counted. Updated rtl/updown8.v so reset has highest priority, then load, then enable/count. The testbench reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 6  **Tokens:** 17780 in / 516 out  **Cost:** $0.0020  **Elapsed:** 8.9s  **Sessions:** 1
