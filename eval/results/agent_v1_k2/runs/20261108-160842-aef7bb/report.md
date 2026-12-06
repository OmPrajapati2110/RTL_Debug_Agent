# Run 20261108-160842-aef7bb

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Rise pulse occurs correctly on rising edge of sig. Design fixed: rise = sig & ~prev, fall = ~sig & prev instead of both using same logic. Test passes with zero errors.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 395}

**Steps:** 7  **Tokens:** 15225 in / 1268 out  **Cost:** $0.0000  **Elapsed:** 27.6s  **Sessions:** 1
