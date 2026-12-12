# Run 20261209-175502-31d83a

**Request:** The priority encoder should report the highest set request bit, but it doesn't. Fix it.

**Status:** fixed

**Summary:** The descending loop allowed later low-bit assignments to overwrite higher-bit matches, so the encoder selected the lowest set bit. Changed the loop to iterate upward, making the highest set bit win. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/prio_enc8.v", "bytes": 392}

**Steps:** 6  **Tokens:** 16329 in / 564 out  **Cost:** $0.0019  **Elapsed:** 10.2s  **Sessions:** 1
