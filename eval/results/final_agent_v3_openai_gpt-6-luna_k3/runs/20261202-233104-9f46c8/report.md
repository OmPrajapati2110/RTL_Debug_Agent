# Run 20261202-233104-9f46c8

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Corrected Gray-to-binary decoding to use cumulative XOR: each lower binary bit is the decoded bit above it XOR the corresponding Gray bit. Simulation reports TEST PASSED, and formal assertions are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 14967 in / 527 out  **Cost:** $0.0018  **Elapsed:** 9.3s  **Sessions:** 1
