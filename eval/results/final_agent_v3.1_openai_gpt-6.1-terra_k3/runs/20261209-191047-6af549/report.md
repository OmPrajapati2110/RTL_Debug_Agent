# Run 20261209-191047-6af549

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding to cumulatively XOR the higher decoded binary bit. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 5  **Tokens:** 14237 in / 482 out  **Cost:** $0.0166  **Elapsed:** 14.4s  **Sessions:** 1
