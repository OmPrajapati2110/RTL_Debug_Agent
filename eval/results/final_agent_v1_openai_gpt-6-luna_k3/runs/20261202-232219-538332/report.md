# Run 20261202-232219-538332

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** The Gray-to-binary logic incorrectly XORed adjacent Gray bits. Updated the recurrence to XOR each Gray bit with the already-decoded higher binary bit. The testbench initially failed with 12 errors and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 5  **Tokens:** 8950 in / 458 out  **Cost:** $0.0011  **Elapsed:** 6.2s  **Sessions:** 1
