# Run 20261209-140331-33e5fa

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found the scoreboard update ordering bug: `(busy | set_mask) & ~clr_mask` gives write-back clear priority, so a same-cycle new issue to that register is incorrectly marked free and a dependent instruction can issue early. Changed the update to `(busy & ~clr_mask) | set_mask`, giving the new issue priority. The unit simulation passes, lint succeeds, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 25154 in / 809 out  **Cost:** $0.0029  **Elapsed:** 15.2s  **Sessions:** 1
