# Run 20261210-050559-44fd42

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** fixed

**Summary:** Fixed Gray-to-binary conversion in gray_conv.v. Changed bin_out[i] = gray_in[i+1] ^ gray_in[i] to bin_out[i] = bin_out[i+1] ^ gray_in[i]. The correct Gray-to-binary conversion uses the previously computed binary bit XORed with the current Gray bit. Simulation now passes all 16 test vectors and formal proof returns PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 369}

**Steps:** 7  **Tokens:** 19899 in / 2376 out  **Cost:** $0.0000  **Elapsed:** 46.8s  **Sessions:** 1
