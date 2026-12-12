# Run 20261209-183833-ab3d41

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** fixed

**Summary:** The one-shot timer was fixed to stay busy for exactly 5 cycles instead of 6; the simulation now reports PASSED and formal verification is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 456}

**Steps:** 9  **Tokens:** 19330 in / 625 out  **Cost:** $0.0033  **Elapsed:** 14.1s  **Sessions:** 1
