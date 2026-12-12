# Run 20261209-140320-9e91d0

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder syndrome mapping had data-bit 4 and data-bit 5 correction masks reversed. This caused either single-bit upset to flip the other bit, a case missed by the unit test's selected positions. Swapped the two decoder masks; the encoder and testbench were not changed. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 7  **Tokens:** 29942 in / 1044 out  **Cost:** $0.0035  **Elapsed:** 16.2s  **Sessions:** 1
