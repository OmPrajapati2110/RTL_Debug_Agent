# Run 20261209-142023-daeaa7

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder mapped syndrome 1001 to data bit 5 and 1010 to data bit 4, reversing the encoder's data-bit columns. Swapped those two decoder lookup mappings; the encoder and testbench were not changed. The unit simulation reports TEST PASSED, formal properties are PROVEN, and lint passes.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 7  **Tokens:** 29954 in / 1036 out  **Cost:** $0.0035  **Elapsed:** 14.4s  **Sessions:** 1
