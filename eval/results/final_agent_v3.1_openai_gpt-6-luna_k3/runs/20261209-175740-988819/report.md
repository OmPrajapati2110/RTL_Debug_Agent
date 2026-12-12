# Run 20261209-175740-988819

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding by cumulatively XORing each Gray bit with the decoded binary bit above it. The binary-to-Gray logic is unchanged. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 401}

**Steps:** 6  **Tokens:** 15654 in / 552 out  **Cost:** $0.0018  **Elapsed:** 10.8s  **Sessions:** 1
