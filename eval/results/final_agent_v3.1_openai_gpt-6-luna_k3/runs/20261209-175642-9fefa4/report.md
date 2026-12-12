# Run 20261209-175642-9fefa4

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The LFSR feedback tap was incorrectly connected to q[2]; the specified polynomial and recurrence use q[3]. Updated the feedback XOR accordingly. The simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 439}

**Steps:** 6  **Tokens:** 16904 in / 579 out  **Cost:** $0.0020  **Elapsed:** 8.6s  **Sessions:** 1
