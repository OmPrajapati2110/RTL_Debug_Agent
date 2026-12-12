# Run 20261209-175738-0f6e33

**Request:** mult4 gives wrong products when b is 8 or more. Please fix it.

**Status:** fixed

**Summary:** The multiplier omitted b[3] because its partial-product loop ran only for i=0..2. Extended the loop to cover all four bits. The supplied simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/mult4.v", "bytes": 291}

**Steps:** 6  **Tokens:** 14889 in / 493 out  **Cost:** $0.0017  **Elapsed:** 8.5s  **Sessions:** 1
