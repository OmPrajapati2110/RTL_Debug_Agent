# Run 20261210-041741-418d6e

**Request:** rise should pulse for one cycle on a rising edge of sig, but the test fails. Please fix.

**Status:** fixed

**Summary:** Fixed edge_detect.v: rise was incorrectly assigned ~sig & prev instead of sig & ~prev. The testbench checks combinational edge detection, so corrected the rise logic to match.

**Approved writes:**
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 1255}
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 392}
- {"ok": true, "path": "rtl/edge_detect.v", "bytes": 393}

**Steps:** 13  **Tokens:** 64885 in / 18087 out  **Cost:** $0.0000  **Elapsed:** 343.7s  **Sessions:** 1
