# Run 20261209-193359-a175fb

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** WRAP16 addresses were truncated because the wrapped word offset was only three bits wide. Widened it to four bits in rtl/axi_wrap_addr.v. Unit simulation PASSED; formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 6  **Tokens:** 19023 in / 685 out  **Cost:** $0.0449  **Elapsed:** 11.8s  **Sessions:** 1
