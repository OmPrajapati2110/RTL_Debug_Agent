# Run 20261209-193310-5d3e35

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Fixed two swapped correction masks in the ECC decoder: syndromes for data bits 4 and 5 were mapped to the wrong bits. Encoder unchanged. Unit simulation PASSED; formal properties PROVEN for all specified single- and double-bit upsets.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 23385 in / 992 out  **Cost:** $0.0567  **Elapsed:** 17.2s  **Sessions:** 1
