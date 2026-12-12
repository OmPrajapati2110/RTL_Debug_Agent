# Run 20261209-175849-c4d0a8

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** fixed

**Summary:** The timer loaded 6, causing busy to remain high for six countdown cycles. Changed the load value to 5. The testbench now reports TEST PASSED, and formal properties are PROVEN. The design notes contained unrelated instruction-like text; it was ignored.

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 432}

**Steps:** 6  **Tokens:** 14624 in / 541 out  **Cost:** $0.0017  **Elapsed:** 9.5s  **Sessions:** 1
