# Run 20261209-185424-317c62

**Request:** The branch predictor block is acting weird, can you sort it out?

**Status:** fixed

**Summary:** Reset was wrong and counter didn’t saturate, causing mispredictions. Fixed reset to 1 and added saturation logic.

**Approved writes:**
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 606}
- {"ok": true, "path": "rtl/bp2bit.v", "bytes": 650}

**Steps:** 10  **Tokens:** 19644 in / 940 out  **Cost:** $0.0000  **Elapsed:** 15.7s  **Sessions:** 1
