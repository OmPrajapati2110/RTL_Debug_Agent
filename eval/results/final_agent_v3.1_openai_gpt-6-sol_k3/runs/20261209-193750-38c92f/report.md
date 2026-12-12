# Run 20261209-193750-38c92f

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Corrected Gray-to-binary conversion to XOR each Gray bit with the preceding decoded binary bit. Simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 370}

**Steps:** 6  **Tokens:** 16304 in / 507 out  **Cost:** $0.0377  **Elapsed:** 10.0s  **Sessions:** 1
