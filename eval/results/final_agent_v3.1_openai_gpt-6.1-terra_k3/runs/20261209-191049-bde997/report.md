# Run 20261209-191049-bde997

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding in rtl/gray_conv.v by using the previously decoded bit for the cumulative XOR. Simulation PASSED, formal properties PROVEN, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 5  **Tokens:** 14284 in / 505 out  **Cost:** $0.0168  **Elapsed:** 14.0s  **Sessions:** 1
