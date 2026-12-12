# Run 20261209-183639-618114

**Request:** When load and en are both high, the counter should load din, but it counts instead. Please fix.

**Status:** fixed

**Summary:** The counter incorrectly prioritized 'en' over 'load', causing it to count instead of load when both were high. The priority was fixed, and the design now works as expected.

**Approved writes:**
- {"ok": true, "path": "rtl/updown8.v", "bytes": 462}

**Steps:** 10  **Tokens:** 28190 in / 678 out  **Cost:** $0.0046  **Elapsed:** 16.2s  **Sessions:** 1
