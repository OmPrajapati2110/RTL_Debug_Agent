# Run 20261209-190340-d47e76

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Corrected swapped syndrome masks for data bits 4 and 5 in rtl/secded_dec.v; the encoder is unchanged. The existing unit test passes, the exhaustive single/double-upset regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 7  **Tokens:** 31303 in / 1826 out  **Cost:** $0.0404  **Elapsed:** 36.5s  **Sessions:** 1
