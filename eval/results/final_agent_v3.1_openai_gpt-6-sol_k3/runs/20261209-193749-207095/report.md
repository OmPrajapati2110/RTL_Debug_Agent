# Run 20261209-193749-207095

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Corrected Gray-to-binary decoding to XOR each Gray bit with the previously decoded binary bit. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 16295 in / 498 out  **Cost:** $0.0376  **Elapsed:** 8.8s  **Sessions:** 1
