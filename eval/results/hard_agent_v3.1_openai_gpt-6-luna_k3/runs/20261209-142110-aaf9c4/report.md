# Run 20261209-142110-aaf9c4

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Found the WRAP address arithmetic issue: the intermediate addition was too narrow, so carry was discarded before masking, affecting rollover in longer bursts. Updated the RTL to compute the sum at 5-bit width and apply the wrap mask to its low bits. The supplied simulation reports TEST PASSED, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 922}

**Steps:** 6  **Tokens:** 19701 in / 802 out  **Cost:** $0.0024  **Elapsed:** 10.5s  **Sessions:** 1
