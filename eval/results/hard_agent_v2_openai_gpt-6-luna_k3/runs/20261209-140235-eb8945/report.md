# Run 20261209-140235-eb8945

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found a width truncation in the wrap-position calculation: `off` was 3 bits, so the 4-bit word-index sum was truncated before masking. Changed `off` to 4 bits, preserving WRAP16 position calculation. The provided address-generator unit test passed before and after the change; lint also passed before the change.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 7  **Tokens:** 12739 in / 648 out  **Cost:** $0.0016  **Elapsed:** 15.6s  **Sessions:** 1
