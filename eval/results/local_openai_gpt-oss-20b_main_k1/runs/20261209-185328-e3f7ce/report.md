# Run 20261209-185328-e3f7ce

**Request:** gray_conv converts binary to Gray fine but Gray back to binary is wrong. Fix it.

**Status:** blocked

**Summary:** {"status":"fixed","summary":"Gray-to-binary conversion corrected; simulation and formal proofs now pass.","fix_note":"Propagation uses bin_out[i+1] ^ gray_in[i]."}

**Approved writes:**
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 488}
- {"ok": true, "path": "rtl/gray_conv.v", "bytes": 502}

**Steps:** 14  **Tokens:** 34214 in / 1757 out  **Cost:** $0.0000  **Elapsed:** 28.4s  **Sessions:** 1
