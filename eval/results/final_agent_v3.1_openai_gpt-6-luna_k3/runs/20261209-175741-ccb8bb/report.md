# Run 20261209-175741-ccb8bb

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding: each output bit is now the XOR prefix of Gray input bits from the MSB through that bit. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 401}

**Steps:** 6  **Tokens:** 16412 in / 540 out  **Cost:** $0.0019  **Elapsed:** 9.5s  **Sessions:** 1
