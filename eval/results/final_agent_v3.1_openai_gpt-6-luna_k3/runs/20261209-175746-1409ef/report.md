# Run 20261209-175746-1409ef

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary decoding: each lower binary bit now XORs its Gray bit with the already-decoded higher binary bit. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 15964 in / 522 out  **Cost:** $0.0019  **Elapsed:** 9.6s  **Sessions:** 1
