# Run 20261209-182800-b5d18f

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** blocked

**Summary:** The design fix for the AXI WRAP address generator did not resolve all issues, leading to multiple failures in the simulation. Further debugging required.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 955}

**Steps:** 19  **Tokens:** 87828 in / 1508 out  **Cost:** $0.0141  **Elapsed:** 34.3s  **Sessions:** 1
