# RTL Debug Studio (the desktop app)

RTL Debug Studio is the window version of the agent. You open a design folder (or one of the 40 example bugs), describe the problem, and watch each step. Every change is shown as a diff, and nothing is written until you press **Approve and write**. The same window shows the Verilog, the waveforms, the formal proof, and your evaluation results.

It runs on Mac, Windows and Linux. Everything runs on your own computer: the app is a small local server on `127.0.0.1` that only this computer can reach, shown in a native window or a browser tab.

## Start it

| Computer | First time | Every time after |
|---|---|---|
| **Mac** | `bash scripts/setup_mac.sh` (installs Python and Icarus Verilog) | double-click `launch/RTL Debug Studio (Mac).command`, or run `python -m rtl_agent app` |
| **Windows 10/11** | install Python 3.10+ from python.org (tick "Add to PATH") and Icarus Verilog (see below) | double-click `launch\RTL Debug Studio (Windows).bat` |
| **Linux** | `sudo apt install iverilog python3-venv` | `bash launch/start-studio-linux.sh` |

The first start takes about a minute while it installs the Python packages into `.venv`. After that it opens in a few seconds. For the formal proof, also run `bash scripts/setup_formal_mac.sh` once (Mac) or install SymbiYosys, Yosys and Z3 (Linux).

If macOS says it can't verify the developer of the `.command` file, right-click it, choose **Open**, then **Open** again. This happens once.

**Windows simulator.** Install Icarus Verilog with the installer from bleyer.org/icarus (it goes to `C:\iverilog`), or unpack OSS CAD Suite to `C:\oss-cad-suite`. The app finds either folder. The formal tools are tested on Mac and Linux; on Windows they are best effort, or use WSL.

```bash
python -m rtl_agent app              # native window if pywebview is installed, else a browser tab
python -m rtl_agent app --browser    # always a browser tab
```

## Choose a model

| Choice in the model menu | Needs | Your code goes to |
|---|---|---|
| A model in **LM Studio** or **Ollama** | the program running with a model loaded | nowhere: it stays on this computer |
| **Recorded run** (example bugs only) | nothing | nowhere: a real GPT-6 Luna run from the final evaluation is replayed through the real simulator and tools. Good for a demo without a key or internet. |
| **GPT-6 Luna** (final results), gpt-4o-mini, GPT-6 Sol | an OpenAI key | OpenAI |
| **Claude Haiku 5.5** | an Anthropic key | Anthropic |
| **Open models hosted by NVIDIA** (Qwen3-Coder 480B, gpt-oss-120b, Gemma 4 31B, Nemotron) | a free key from build.nvidia.com | NVIDIA's hosted service |
| **Your model server**, for example a rented GPU running vLLM or Ollama | its address (ending in `/v1`) in Settings | your server |

The badge next to the menu always says where the code goes. Keys are saved only in this project's `.env` file and are never shown again or sent back to the page.

**Local mode.** With LM Studio or Ollama, the app switches on a harness built for small models: it repairs tool calls written as plain text, fixes common argument mistakes (a missing `tb/` prefix, "done" instead of "fixed"), keeps the history short, and offers the patch tool only after the first simulation. Each repair shows as a grey note in the timeline.

| GPU memory | Suggested open models |
|---|---|
| 8 GB (e.g. RTX 5060) | small models only, such as Nemotron 3 Nano 4B |
| 16 GB | gpt-oss-20b |
| 24–32 GB, or a 24 GB Mac | Gemma 4 26B A4B, Gemma 4 31B, Qwen3.6-35B-A3B |
| 80 GB (rented A100/H100) | Qwen3.8-27B, gpt-oss-120b |

## What the screen shows

| Area | What it's for |
|---|---|
| Left | open a folder or an example bug; the files (teal dot: the assistant may change it with your approval; grey: locked; "changed": edited since you opened it); past runs; what the assistant has learned |
| Middle | your request, then each step as it happens: tests, files read, waveforms, proofs, safety notes, the approval card, and the final report with buttons for the before/after views |
| **Code** | Verilog with highlighting and line numbers. **Before vs after** shows the original and the current file side by side (or the proposed change while it waits for approval). Signal names are links: click one to add it to the waveform. For a testbench: **Run this test** and **Show waveform**. |
| **Waveform** | a scope view of every testbench signal (and, under **Signals**, the design's internal ones). **Before fix** runs the test on the design as you opened it, **Now** on the current design, and **Compare** stacks both and marks in red every cycle where they differ, naming the first difference. Click a cycle to read every value there; hover for a value; switch hex, decimal or binary; zoom. Click a signal name to see the Verilog line that drives it and jump to it. **VCD** saves the waveform for GTKWave. The expand button makes the panel full width. |
| **Proof** | the formal result for the current design or the design before the fix, the engineer's properties with the failing assertion highlighted, and the solver's counterexample drawn as a waveform with the failing step marked |
| **Results** | your evaluation runs (pass rate, pass^k, held-out, wrong "fixed" claims, cost) and a link to the full dashboard |

When a run on an example bug ends, the app also runs the **independent checks** the assistant never saw: the hidden randomized test and a formal re-check.

**Stop** ends the run after the current step. The run is saved as interrupted and can be resumed from the command line (`python -m rtl_agent resume <run-id>`).

## Safety in the app

| Rule | How it's enforced |
|---|---|
| Only this computer can use the app | the server listens on `127.0.0.1` only, and every request needs a random token made at launch |
| Nothing is written without you | the write tool needs an approval token bound to the exact file and content you approved |
| Tests and proof rules can't be changed | `tb/`, `formal/` and `docs/` are read-only in the tool server, whatever the model asks |
| The app can't read outside the design | every path is checked to stay inside the opened folder; waveforms only run testbenches under `tb/` |
| Keys stay private | keys are written to `.env` and never returned to the page |
| Text from tools is data, not orders | simulator output and files are wrapped as untrusted and screened for planted instructions; the timeline shows a red note when it finds some |

More detail is in [THREAT_MODEL.md](THREAT_MODEL.md).

## For developers

| File | Role |
|---|---|
| `rtl_agent/app/server.py` | Starlette app: the API, the live event stream (server-sent events), the approval hand-off, waveform and proof endpoints, recorded-run replay |
| `rtl_agent/app/desktop.py` | starts the server on a free port and opens the window |
| `rtl_agent/app/static/` | the page: `index.html`, `app.css`, `app.js` (plain JavaScript, no build step, works offline) |
| `rtl_agent/verify.py` | `wave_data()`: every signal sampled per clock cycle for the viewer |
| `tests/test_app.py` | API tests with the simulated model: token, key privacy, path checks, approve and deny flows, waveform data, drivers, VCD |

The agent itself is unchanged: the app passes its own approval and question functions to the same `Agent` class the command line uses, and listens to the same trace events.
