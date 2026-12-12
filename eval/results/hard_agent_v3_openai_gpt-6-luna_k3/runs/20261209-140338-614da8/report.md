# Run 20261209-140338-614da8

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found the priority bug: the scoreboard applied write-back clearing after setting an issued destination, so simultaneous write-back and reissue of the same register left it marked free. Changed the update to clear first and then set, preserving the newer pending write. The provided simulation passes and formal properties are PROVEN. Note: the optional regression test was invalid because its first issue reads register 0 while the testbench leaves it unbusy, so it did not test the intended same-register collision.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 8  **Tokens:** 30382 in / 1108 out  **Cost:** $0.0036  **Elapsed:** 16.3s  **Sessions:** 1
