# Run 20261209-140214-01e9ce

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** The existing unit test passed, but the scoreboard had two same-cycle ordering bugs: it stalled a source even when its write-back completed that cycle, and write-back clear priority could erase a newly issued destination with the same register number. Updated RAW eligibility to account for matching write-back and gave a new issue set priority over clear. Re-ran tb/tb_scoreboard.v; it reports TEST PASSED.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1453}

**Steps:** 5  **Tokens:** 12270 in / 761 out  **Cost:** $0.0016  **Elapsed:** 9.0s  **Sessions:** 1
