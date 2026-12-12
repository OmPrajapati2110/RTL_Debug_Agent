# Run 20261210-051731-74abef

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** fixed

**Summary:** The one-shot timer was initializing counter to 6 instead of 5, causing busy to be high for 6 cycles instead of the required 5. Fixed by changing line 11 from cnt <= 3'd6 to cnt <= 3'd5. Simulation now passes and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 431}

**Steps:** 10  **Tokens:** 32621 in / 2829 out  **Cost:** $0.0000  **Elapsed:** 56.5s  **Sessions:** 1
