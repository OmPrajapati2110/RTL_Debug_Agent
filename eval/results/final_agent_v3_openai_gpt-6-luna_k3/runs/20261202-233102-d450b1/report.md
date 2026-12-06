# Run 20261202-233102-d450b1

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding: each lower binary bit now XORs the decoded higher binary bit with the corresponding Gray bit. Simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 15634 in / 525 out  **Cost:** $0.0018  **Elapsed:** 8.3s  **Sessions:** 1
