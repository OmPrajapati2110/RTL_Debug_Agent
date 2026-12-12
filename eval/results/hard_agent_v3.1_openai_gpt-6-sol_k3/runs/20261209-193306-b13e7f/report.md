# Run 20261209-193306-b13e7f

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Decoder syndrome entries for data bits 4 and 5 had their correction masks swapped. Fixed only the decoder; the unit test PASSED and formal verification PROVEN for all specified single- and double-bit upsets.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 24279 in / 982 out  **Cost:** $0.0584  **Elapsed:** 15.9s  **Sessions:** 1
