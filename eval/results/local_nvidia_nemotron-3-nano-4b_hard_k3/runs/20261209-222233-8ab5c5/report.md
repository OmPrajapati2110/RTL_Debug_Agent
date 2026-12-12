# Run 20261209-222233-8ab5c5

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Identified RAW hazard in scoreboard where issuing a write-back to destination register in same cycle caused premature clearing of busy flag, violating 'an issued write is always pending'. Fixed by preserving busy[dst] when issue and wb_reg are equal. Verified with simulation (PASSED) and formal proof (PROVEN). No testbench changes needed.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 974}

**Steps:** 9  **Tokens:** 28837 in / 7517 out  **Cost:** $0.0000  **Elapsed:** 119.3s  **Sessions:** 1
