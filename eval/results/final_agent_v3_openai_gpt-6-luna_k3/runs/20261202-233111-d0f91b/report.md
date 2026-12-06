# Run 20261202-233111-d0f91b

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** Root cause: the RTL checked en before load, so simultaneous load and enable performed a count. Updated the priority to reset > load > enable. The testbench reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 6  **Tokens:** 17980 in / 555 out  **Cost:** $0.0021  **Elapsed:** 8.3s  **Sessions:** 1
