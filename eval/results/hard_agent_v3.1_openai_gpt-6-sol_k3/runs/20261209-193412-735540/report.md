# Run 20261209-193412-735540

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** WRAP16 addresses were wrong because the word offset was truncated to three bits. Widened it to four bits. The unit simulation PASSED and formal properties are PROVEN on the corrected design.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 6  **Tokens:** 19707 in / 703 out  **Cost:** $0.0464  **Elapsed:** 11.4s  **Sessions:** 1
