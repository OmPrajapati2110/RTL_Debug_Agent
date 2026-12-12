# Run 20261209-140052-cea7de

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder's syndrome lookup mapped d4 (syndrome 1001) to bit 5 and d5 (syndrome 1010) to bit 4. Swapped those two decoder mappings; encoder and testbench were left unchanged. The provided simulation reports TEST PASSED and RTL lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 5  **Tokens:** 14255 in / 952 out  **Cost:** $0.0019  **Elapsed:** 10.8s  **Sessions:** 1
