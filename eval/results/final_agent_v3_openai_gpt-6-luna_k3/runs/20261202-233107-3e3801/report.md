# Run 20261202-233107-3e3801

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding in rtl/gray_conv.v: each lower binary bit now XORs its Gray bit with the already-decoded higher binary bit. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 15335 in / 530 out  **Cost:** $0.0018  **Elapsed:** 8.8s  **Sessions:** 1
