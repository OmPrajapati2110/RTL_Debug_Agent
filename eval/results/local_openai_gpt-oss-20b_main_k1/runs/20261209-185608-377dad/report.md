# Run 20261209-185608-377dad

**Request:** The one-shot timer stays busy for 6 cycles instead of 5. Read the design notes if needed and fix it.

**Status:** blocked

**Summary:** <|channel|>final <|constrain|>commentary to=functions.finish<|constrain|>json<|message|>{"status":"fixed","summary":"Busy signal stayed high for six cycles because counter was initialized to 6. Set it to 5.","fix_note":"Set start condition to load counter with 5 instead of 6."}

**Approved writes:**
- {"ok": true, "path": "rtl/oneshot5.v", "bytes": 492}

**Steps:** 12  **Tokens:** 24351 in / 1071 out  **Cost:** $0.0000  **Elapsed:** 17.9s  **Sessions:** 1
