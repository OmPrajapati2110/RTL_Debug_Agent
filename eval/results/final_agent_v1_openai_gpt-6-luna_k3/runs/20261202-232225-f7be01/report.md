# Run 20261202-232225-f7be01

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** The counter prioritized en over load, so simultaneous load and enable caused a count. Reordered conditions to implement rst > load > en. The supplied simulation now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 5  **Tokens:** 10736 in / 455 out  **Cost:** $0.0013  **Elapsed:** 6.1s  **Sessions:** 1
