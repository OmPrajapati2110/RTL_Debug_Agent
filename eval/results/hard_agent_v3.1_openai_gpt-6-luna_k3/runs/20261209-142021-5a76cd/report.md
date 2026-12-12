# Run 20261209-142021-5a76cd

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder lookup entries for syndromes 1001 and 1010 were swapped, causing d4 and d5 single-bit upsets to correct the other bit. Corrected those two mappings only; the encoder was not changed. The supplied simulation passes, formal properties are PROVEN, and RTL lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 7  **Tokens:** 28417 in / 1005 out  **Cost:** $0.0033  **Elapsed:** 13.9s  **Sessions:** 1
