# Run 20261209-190516-2a711a

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Widened the wrap offset from 3 to 4 bits, fixing premature wrapping and incorrect addresses in 16-beat bursts. The original unit test omitted WRAP16. The unit test and new WRAP16 regression pass; formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 6  **Tokens:** 21325 in / 1357 out  **Cost:** $0.0281  **Elapsed:** 25.0s  **Sessions:** 1
