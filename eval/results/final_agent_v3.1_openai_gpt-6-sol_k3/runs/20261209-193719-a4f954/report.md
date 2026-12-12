# Run 20261209-193719-a4f954

**Request:** The arithmetic right shift loses the sign for negative inputs. Fix it.

**Status:** fixed

**Summary:** Cast the input to signed before the arithmetic right shift, preserving the sign bit. Simulation PASSED and formal properties PROVEN.

**Approved writes:**
- {"ok": true, "path": "rtl/ashr8.v", "bytes": 210}

**Steps:** 7  **Tokens:** 20711 in / 453 out  **Cost:** $0.0460  **Elapsed:** 10.8s  **Sessions:** 1
