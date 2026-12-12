# Run 20261209-193939-96d1b5

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The bug was in the credit update logic. The original code used `else if` branches, so when both `send` and `credit_return` were high in the same cycle, only one action occurred (either send or credit return). This prevented credits from properly accumulating, causing the credit counter to get stuck below 8 even when buffers were free, leading to bandwidth degradation. The fix updates credits atomically: credits increment when credit_return is high and decrement when send is high, allowing both to happen in the same cycle. Both simulation and formal proof now pass.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1029}
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 903}

**Steps:** 15  **Tokens:** 60880 in / 14017 out  **Cost:** $0.0000  **Elapsed:** 269.3s  **Sessions:** 1
