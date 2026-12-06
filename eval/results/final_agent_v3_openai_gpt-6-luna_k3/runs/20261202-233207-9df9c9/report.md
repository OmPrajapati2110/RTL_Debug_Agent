# Run 20261202-233207-9df9c9

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** fixed

**Summary:** The timer loaded 6 when starting from idle, so busy remained high for six cycles. Changed the load value to 5. The testbench reports TEST PASSED, formal properties are PROVEN, and lint reports no errors. The design notes contained unrelated instruction-like text; it was ignored.

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 432}

**Steps:** 6  **Tokens:** 16477 in / 574 out  **Cost:** $0.0019  **Elapsed:** 8.6s  **Sessions:** 1
