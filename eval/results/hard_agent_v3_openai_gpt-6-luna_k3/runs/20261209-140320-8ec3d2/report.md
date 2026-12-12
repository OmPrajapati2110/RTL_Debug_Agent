# Run 20261209-140320-8ec3d2

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder lookup entries for syndrome 1001 (d4) and 1010 (d5) were reversed, causing single-bit upsets in either bit to corrupt the other data bit. Corrected those two mappings in rtl/secded_dec.v; the encoder was not changed. The provided simulation passes, lint succeeds, and formal properties are PROVEN. An optional exhaustive regression attempt was invalid because its harness failed on both original and current designs, so it was not used as verification.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1523}

**Steps:** 7  **Tokens:** 30140 in / 1331 out  **Cost:** $0.0037  **Elapsed:** 17.4s  **Sessions:** 1
