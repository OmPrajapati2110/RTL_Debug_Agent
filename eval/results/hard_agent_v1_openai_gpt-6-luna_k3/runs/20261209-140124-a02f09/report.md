# Run 20261209-140124-a02f09

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: the WRAP offset was only 3 bits wide, truncating the high word-index bit needed for 16-beat bursts. Widened the offset to 4 bits. The provided unit test passes after the change; it only covers WRAP2/4/8, so it does not exercise the WRAP16 case that exposed the bug in system simulation.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 6  **Tokens:** 13563 in / 674 out  **Cost:** $0.0017  **Elapsed:** 10.2s  **Sessions:** 1
