# Run 20261209-140201-9c9925

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder's syndrome map had the data-bit corrections for d4 (syndrome 1001) and d5 (1010) reversed. Updated only rtl/secded_dec.v; encoder and testbench were unchanged. The testbench passed after the fix.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 5  **Tokens:** 13868 in / 887 out  **Cost:** $0.0018  **Elapsed:** 9.4s  **Sessions:** 1
