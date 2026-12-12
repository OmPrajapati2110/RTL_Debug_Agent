# Run 20261209-142025-eeac7e

**Request:** The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the bug in the decoder; the encoder is shared with the memory controller and must not change.

**Status:** fixed

**Summary:** Found the decoder’s syndrome-to-data-bit map had d4 and d5 correction masks reversed: encoder columns are d4=1001 and d5=1010. Swapped those two masks in rtl/secded_dec.v; encoder and testbench were unchanged. The unit simulation reports TEST PASSED and formal properties report PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/secded_dec.v", "bytes": 1629}

**Steps:** 7  **Tokens:** 29452 in / 1005 out  **Cost:** $0.0034  **Elapsed:** 13.3s  **Sessions:** 1
