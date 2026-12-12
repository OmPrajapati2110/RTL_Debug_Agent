# Run 20261209-140049-455a4b

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder's syndrome map swapped the correction masks for data bits d4 and d5: syndrome 1001 must correct d4, and 1010 must correct d5, matching the encoder's parity-check columns. Updated only rtl/secded_dec.v; encoder and testbench were unchanged. Re-ran tb/tb_secded.v and it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 5  **Tokens:** 14178 in / 943 out  **Cost:** $0.0019  **Elapsed:** 11.0s  **Sessions:** 1
