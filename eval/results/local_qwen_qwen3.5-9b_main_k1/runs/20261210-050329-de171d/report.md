# Run 20261210-050329-de171d

**Request:** The pipeline register stalls even when it is empty, so throughput is halved. Please fix it.

**Status:** fixed

**Summary:** The pipeline register's in_ready was incorrectly assigned as out_ready, causing unnecessary stalling when empty. Fixed by changing to in_ready = out_ready | ~out_valid, allowing data acceptance when the register is empty. Simulation now passes and formal proof is PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/pipe_reg.v", "bytes": 725}

**Steps:** 8  **Tokens:** 24660 in / 4452 out  **Cost:** $0.0000  **Elapsed:** 85.2s  **Sessions:** 1
