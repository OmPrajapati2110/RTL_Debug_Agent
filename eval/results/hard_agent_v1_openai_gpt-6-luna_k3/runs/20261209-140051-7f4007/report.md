# Run 20261209-140051-7f4007

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder's syndrome map swapped the correction masks for data bits d4 and d5. Corrected those two entries in rtl/secded_dec.v without changing the encoder. The supplied decoder test passed before and after the change; its vectors did not exercise d4/d5, which explains why it passed despite the bug.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 17689 in / 938 out  **Cost:** $0.0022  **Elapsed:** 12.5s  **Sessions:** 1
