# Tonight: final run (December 2)

| Step | Command (in your project folder, Terminal) | Time |
|---|---|---|
| Copy the update in | `rsync -a --exclude .git --exclude .venv --exclude .env ~/Downloads/rtl-debug-agent/ ./` | 1 min |
| Check everything | `bash scripts/setup_mac.sh` (should end with "32 passed") | 3 min |
| Install formal tools (once) | `bash scripts/setup_formal_mac.sh` | 5–10 min |
| Put your OpenAI key in `.env` | open `.env`, line `OPENAI_API_KEY=sk-...` (never paste it in a chat) | 1 min |
| Pick the model | `bash scripts/pilot.sh` — compares gpt-4o-mini and GPT-6 Luna on 4 dev cases, prints `RECOMMENDED: MODEL=...` | 10 min, ~$0.10 |
| Try one case yourself | `python -m rtl_agent demo c19_sync_fifo --provider openai --model <that model>` (type `y` to approve) | 1 min |
| Final run | `MODEL=<that model> bash scripts/run_final.sh` | 1–2 h, ~$3–4 (stops at $4.50) |
| Look at results | `open submission/DASHBOARD.html` | — |
| Commit and push | `git add -A && git commit -m "Final results" && git push` | 1 min |

If it stops (Wi-Fi, lid closed), run `bash scripts/run_final.sh` again: finished trials are kept.

**No API key / free option:** start LM Studio's server, then `PROVIDER=lmstudio K=2 SYSTEMS="baseline agent_v2 agent_v3" bash scripts/run_final.sh` and leave it overnight.

**Rented GPU instead:** run vLLM or LM Studio on the server, then
`LMSTUDIO_BASE_URL=http://<server-ip>:8000/v1 LMSTUDIO_PARALLEL=1 PROVIDER=lmstudio bash scripts/run_final.sh`.

Live demo for class: `python -m rtl_agent demo c19_sync_fifo --provider openai` (or `c01_bcd_counter`, `h06_rr_arbiter`).
