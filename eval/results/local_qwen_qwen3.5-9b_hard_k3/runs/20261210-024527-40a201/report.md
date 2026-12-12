# Run 20261210-024527-40a201

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Found RAW hazard bug in scoreboard.v: original logic combined setting (issue) and clearing (write-back) in single always block, causing a race when dst == wb_reg in same cycle. Fixed by separating into two stages: clear write-backs first, then mark new issues. Simulation passes and formal verification now PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1415}

**Steps:** 9  **Tokens:** 42957 in / 11245 out  **Cost:** $0.0000  **Elapsed:** 216.1s  **Sessions:** 1
