# Run 20261209-193306-f264da

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Corrected the decoder's swapped syndrome mappings for data bits 4 and 5; the encoder was unchanged. Unit simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 22709 in / 941 out  **Cost:** $0.0548  **Elapsed:** 16.4s  **Sessions:** 1
