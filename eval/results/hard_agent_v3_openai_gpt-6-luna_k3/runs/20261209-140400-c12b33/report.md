# Run 20261209-140400-c12b33

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The address offset was only 3 bits wide, truncating word positions 8–15 in 16-beat WRAP bursts and causing address aliasing. Widened the intermediate offset to 4 bits while retaining the configured window mask. Simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 998}

**Steps:** 6  **Tokens:** 17083 in / 766 out  **Cost:** $0.0021  **Elapsed:** 11.2s  **Sessions:** 1
