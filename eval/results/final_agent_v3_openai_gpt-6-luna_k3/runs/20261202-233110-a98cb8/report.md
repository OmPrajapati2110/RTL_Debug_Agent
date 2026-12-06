# Run 20261202-233110-a98cb8

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** The counter gave enable priority over load, contrary to the documented reset > load > enable ordering. Reordered the branches so load captures din when load and en are both high. Simulation reports TEST PASSED and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 441}

**Steps:** 6  **Tokens:** 17764 in / 509 out  **Cost:** $0.0020  **Elapsed:** 8.6s  **Sessions:** 1
