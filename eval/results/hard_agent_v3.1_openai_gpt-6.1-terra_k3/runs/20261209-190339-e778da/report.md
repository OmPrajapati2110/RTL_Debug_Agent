# Run 20261209-190339-e778da

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Corrected swapped d4/d5 syndrome masks in rtl/secded_dec.v; the encoder was unchanged. The original unit test omitted those bit positions. Unit simulation PASSED, exhaustive upset regression failed before and PASSED after, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 6  **Tokens:** 27975 in / 1880 out  **Cost:** $0.0374  **Elapsed:** 36.8s  **Sessions:** 1
