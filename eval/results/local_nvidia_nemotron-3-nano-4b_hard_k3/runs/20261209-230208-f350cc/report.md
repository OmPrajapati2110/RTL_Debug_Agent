# Run 20261209-230208-f350cc

**Request:** Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.

**Status:** blocked

**Summary:** I've realized the issue. The formal properties expect that when the FIFO is full (`count == 8`), new inputs can still be accepted **if** `out_ready` is high, so that a word is output this cycle and there's space for the next input.

My fix was too aggressive - I made it only accept when not full regardless of `out_ready`. The correct behavior is: `in_ready = !full || out_ready`.

Let me revert to match formal expectations:

```verilog
assign in_ready = !full || out_ready;
```

This allows input acceptance when:
1. FIFO has space (`!full`), OR
2. A word is being output this cycle (`out_ready` true), so there will be space next cycle.

Let me propose the corrected patch.
```

**Approved writes:**
- {"ok": true, "path": "rtl/fifo8.v", "bytes": 1152}

**Steps:** 15  **Tokens:** 90073 in / 20609 out  **Cost:** $0.0000  **Elapsed:** 331.0s  **Sessions:** 1
