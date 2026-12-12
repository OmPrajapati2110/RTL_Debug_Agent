# Run 20261209-142009-6bce2e

**Request:** In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, although the receiver reports free buffers. The credit counter's unit test passes. Please find and fix the bug.

**Status:** fixed

**Summary:** Root cause: when send and credit_return occurred together, send priority decremented credits and discarded the return. Repeated overlaps leaked credits until the sender stalled despite freed receiver buffers. Updated the counter so simultaneous events cancel; a return at full capacity is still ignored. The existing simulation reports TEST PASSED, and formal properties are PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/credit_tx.v", "bytes": 1106}

**Steps:** 7  **Tokens:** 22600 in / 711 out  **Cost:** $0.0026  **Elapsed:** 11.5s  **Sessions:** 1
