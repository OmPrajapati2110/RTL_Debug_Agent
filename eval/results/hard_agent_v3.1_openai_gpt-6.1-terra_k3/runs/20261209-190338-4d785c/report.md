# Run 20261209-190338-4d785c

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Corrected swapped syndrome masks for data bits 4 and 5 in the decoder; the encoder is unchanged. The existing unit test omitted both bits. Unit simulation passed, an exhaustive single/double-upset regression failed before and passed after the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 31825 in / 1891 out  **Cost:** $0.0413  **Elapsed:** 37.9s  **Sessions:** 1
