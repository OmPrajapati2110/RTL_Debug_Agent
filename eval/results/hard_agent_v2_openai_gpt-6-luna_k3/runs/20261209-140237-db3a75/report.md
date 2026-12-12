# Run 20261209-140237-db3a75

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The address concatenation was 11 bits: the 3-bit offset made the word-index field one bit short, shifting/truncating address fields when assigned to the 12-bit output. Changed the offset to 4 bits, preserving the intended 12-bit field layout. The supplied address-generator testbench reports TEST PASSED after the change.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 944}

**Steps:** 7  **Tokens:** 12795 in / 675 out  **Cost:** $0.0016  **Elapsed:** 16.0s  **Sessions:** 1
