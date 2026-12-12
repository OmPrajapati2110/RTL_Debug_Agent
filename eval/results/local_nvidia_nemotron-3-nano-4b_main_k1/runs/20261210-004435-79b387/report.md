# Run 20261210-004435-79b387

**Request:** The 8-bit LFSR doesn't produce the sequence the spec says. Can you fix it?

**Status:** fixed

**Summary:** The 8-bit LFSR in rtl/lfsr8.v had incorrect feedback logic: it used q[2] instead of q[3]. The patch changed the XOR to use bits at positions 7,5,4,3. Simulation passed all testbench assertions and formal proof succeeded.

**Approved writes:**
- {"ok": true, "path": "rtl/lfsr8.v", "bytes": 438}

**Steps:** 9  **Tokens:** 30738 in / 2329 out  **Cost:** $0.0000  **Elapsed:** 39.0s  **Sessions:** 1
