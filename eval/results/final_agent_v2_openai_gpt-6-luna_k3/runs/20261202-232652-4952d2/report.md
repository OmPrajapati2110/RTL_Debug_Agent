# Run 20261202-232652-4952d2

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Gray-to-binary conversion incorrectly XORed adjacent Gray bits. Changed the decode recurrence to XOR each Gray bit with the already-decoded higher binary bit. The testbench initially failed with 12 errors and now reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 5  **Tokens:** 8972 in / 464 out  **Cost:** $0.0011  **Elapsed:** 6.7s  **Sessions:** 1
