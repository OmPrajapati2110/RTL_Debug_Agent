# Run 20261209-140404-41a5cb

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was a 3-bit intermediate offset, which dropped the top word-index bit for 16-beat WRAP bursts. Widened it to 4 bits. The provided simulation passes, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 7  **Tokens:** 24472 in / 697 out  **Cost:** $0.0028  **Elapsed:** 11.6s  **Sessions:** 1
