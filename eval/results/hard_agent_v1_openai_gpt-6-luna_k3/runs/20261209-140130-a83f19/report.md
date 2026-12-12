# Run 20261209-140130-a83f19

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The address generator declared the wrapped word offset as 3 bits, truncating the 4th index bit needed for larger WRAP windows. Changed it to 4 bits. The supplied unit test passes after the change; note that this test only iterates len_sel 0 through 2, so it does not exercise WRAP16 (len_sel 3), where the truncation is relevant.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 5  **Tokens:** 10967 in / 681 out  **Cost:** $0.0014  **Elapsed:** 8.5s  **Sessions:** 1
