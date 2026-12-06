# Run 20261202-233058-5307c2

**Request:** mult4 gives wrong products when b is 8 or more. Please fix it.

**Status:** fixed

**Summary:** The shift-and-add loop omitted b[3], causing incorrect products when the top bit of b was set. Updated the loop to process all four bits. The testbench reports TEST PASSED, lint succeeds, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mult4.v", "bytes": 291}

**Steps:** 6  **Tokens:** 14738 in / 520 out  **Cost:** $0.0017  **Elapsed:** 8.3s  **Sessions:** 1
