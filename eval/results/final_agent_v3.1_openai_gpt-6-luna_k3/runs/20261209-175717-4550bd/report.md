# Run 20261209-175717-4550bd

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** The shift operand was unsigned, causing `>>>` to zero-fill negative values. Updated rtl/ashr8.v to shift a signed 8-bit operand. The testbench reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 265}

**Steps:** 6  **Tokens:** 15527 in / 482 out  **Cost:** $0.0018  **Elapsed:** 8.1s  **Sessions:** 1
