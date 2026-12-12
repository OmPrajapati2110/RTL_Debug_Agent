# Run 20261209-140201-887722

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found decoder lookup error: syndrome 1001 (d4) mapped to d5 and 1010 (d5) mapped to d4. Swapped the two correction masks in rtl/secded_dec.v; encoder was not changed. The existing testbench passed before and after the fix, but does not exercise d4/d5 single-bit flips. Post-change simulation reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 5  **Tokens:** 14184 in / 946 out  **Cost:** $0.0019  **Elapsed:** 10.2s  **Sessions:** 1
