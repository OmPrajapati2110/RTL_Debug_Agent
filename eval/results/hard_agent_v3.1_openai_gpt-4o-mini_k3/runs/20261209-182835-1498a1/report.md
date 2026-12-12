# Run 20261209-182835-1498a1

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Fixed the address calculation in axi_wrap_addr to properly handle wrap bursts for various lengths. All tests passed and formal verification is proven.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 783}
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 835}

**Steps:** 13  **Tokens:** 49325 in / 2057 out  **Cost:** $0.0086  **Elapsed:** 38.3s  **Sessions:** 1
