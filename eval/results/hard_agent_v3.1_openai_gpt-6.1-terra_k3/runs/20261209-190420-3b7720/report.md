# Run 20261209-190420-3b7720

**Request:** We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the write from an earlier instruction has completed. The scoreboard's unit test passes. Please find and fix the bug in the scoreboard.

**Status:** fixed

**Summary:** Fixed simultaneous issue and write-back to the same register: the new pending write now takes priority over clearing busy. The existing unit test passes, the new collision regression fails on the original and passes on the fix, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/scoreboard.v", "bytes": 1162}

**Steps:** 7  **Tokens:** 27915 in / 1603 out  **Cost:** $0.0359  **Elapsed:** 30.3s  **Sessions:** 1
