# Run 20261209-142101-ef189f

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** The WRAP offset was declared only 3 bits wide, truncating the high word-index bit for 16-beat bursts. Widened it to 4 bits while retaining the existing mask logic. The provided simulation passes, formal properties are PROVEN, and RTL lint reports no errors.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 872}

**Steps:** 7  **Tokens:** 22684 in / 721 out  **Cost:** $0.0026  **Elapsed:** 11.3s  **Sessions:** 1
