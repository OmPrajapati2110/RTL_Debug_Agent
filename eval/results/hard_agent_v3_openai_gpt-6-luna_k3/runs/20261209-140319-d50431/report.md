# Run 20261209-140319-d50431

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** The decoder syndrome map had the d4 and d5 columns reversed, causing a single-bit upset in either position to correct the other data bit. Swapped those two decoder mappings only; the encoder was not changed. The provided simulation reports TEST PASSED, lint succeeds, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 8  **Tokens:** 36382 in / 1049 out  **Cost:** $0.0042  **Elapsed:** 16.1s  **Sessions:** 1
