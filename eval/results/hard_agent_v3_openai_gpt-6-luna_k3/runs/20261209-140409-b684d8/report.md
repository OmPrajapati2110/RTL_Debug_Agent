# Run 20261209-140409-b684d8

**Request:** Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the burst length. The address generator's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause was truncation of idx + beat to three bits before applying the wrap mask, which discarded the carry for WRAP16 and produced incorrect addresses. Preserved the full four-bit intermediate sum. The provided simulation passes, formal properties are PROVEN, and lint succeeds.

**Approved writes:**
- {"ok": true, "path": "rtl/axi_wrap_addr.v", "bytes": 938}

**Steps:** 6  **Tokens:** 20970 in / 777 out  **Cost:** $0.0025  **Elapsed:** 10.4s  **Sessions:** 1
