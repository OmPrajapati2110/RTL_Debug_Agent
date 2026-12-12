# Run 20261209-140202-07dd80

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder syndrome map had d4 and d5 correction masks reversed: syndrome 1001 incorrectly flipped d5, and 1010 incorrectly flipped d4. Swapped those two mappings in rtl/secded_dec.v; the shared encoder and testbench were not changed. The provided simulation reports TEST PASSED after the fix. Note: the existing testbench does not exercise data bits d4-d6, but the corrected mapping matches the encoder's documented parity-check columns.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 17689 in / 970 out  **Cost:** $0.0023  **Elapsed:** 12.9s  **Sessions:** 1
