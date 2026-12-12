# Run 20261209-191101-fc2928

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Corrected Gray-to-binary decoding to use cumulative XOR. Simulation PASSED, formal properties PROVEN, and lint passed.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 5  **Tokens:** 13419 in / 494 out  **Cost:** $0.0159  **Elapsed:** 12.8s  **Sessions:** 1
