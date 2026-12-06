# Run 20261202-232658-833a82

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Root cause: en was checked before load, so simultaneous load and enable caused a count. Changed the control priority to rst > load > en. The testbench now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 5  **Tokens:** 10720 in / 451 out  **Cost:** $0.0013  **Elapsed:** 5.8s  **Sessions:** 1
