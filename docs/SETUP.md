# Setup and evaluation instructions

## Quickest: the web app

```bash
bash scripts/setup_app.sh      # Python 3.11+ and Icarus Verilog needed; FORMAL=1 also installs the formal tools
bash scripts/start_app.sh      # http://127.0.0.1:8765
```

The setup script ends with a list of what this machine has. In the app, pick a model mode:

- **Replay** always works: a recorded agent run, replayed through the real simulator and prover.
- **Local** needs LM Studio with a model loaded and its server started (`lms server start`). The design never leaves the machine.
- **Cloud** needs `OPENAI_API_KEY` in `.env`.

Waveforms open in the page; "Open in Surfer" needs `brew install surfer`.

The rest of this page covers the command line and the evaluation.

These steps take a fresh copy of the repository to a full evaluation. They were written for macOS. Linux and WSL work the same way, using `apt` instead of Homebrew.

## 1. Install the tools

You need Python 3.11 or newer, Icarus Verilog 11 or newer, and Git. With [Homebrew](https://brew.sh):

```bash
brew install python@3.12 icarus-verilog git
```

On Ubuntu or WSL, run `sudo apt install python3 python3-venv iverilog git` instead.

## 2. Install the project

```bash
cd rtl-debug-agent
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then open `.env` and replace `sk-your-key-here` with your OpenAI API key. `.env` is listed in `.gitignore`, so the key is never committed.

## 3. Check that it works (offline, free)

```bash
python -m pytest -q
```

All 49 tests should pass. They use fixed model replies, so they need no key and cost nothing.

## 4. Use the application

```bash
python -m rtl_agent run --workspace examples/demo "The BCD counter test is failing. Please find and fix the bug."
```

The agent shows a diff and waits for `y` before writing anything. If you interrupt it with Ctrl-C, you can continue with `python -m rtl_agent resume <run_id>`. To view or manage saved memory, use `python -m rtl_agent memory list`.

## 5. Run the evaluation

```bash
bash scripts/run_first_version.sh            # baseline + agent_v1, k = 3, then builds the submission files
```

You can also run the systems one at a time:

```bash
python -m eval.run_eval --system baseline --k 3 --tag baseline_k3
python -m eval.run_eval --system agent_v1 --k 3 --tag agent_v1_k3
python -m eval.run_eval --system agent_v2 --k 3 --tag agent_v2_k3      # final version
python -m eval.make_report --baseline eval/results/baseline_k3 --v1 eval/results/agent_v1_k3
```

**Model and settings.** The reported run used NVIDIA Nemotron 3 Nano 4B in LM Studio (`K=2 PROVIDER=lmstudio MODEL=nvidia/nemotron-3-nano-4b bash scripts/run_first_version.sh`), at temperature 0.7, with 2 trials per case and a 600 s trial budget. The default with an API key is OpenAI `gpt-4o-mini` with 3 trials per case. Each run is limited to 20 model calls and $0.25. Three trials run in parallel; use `--workers 1` if you hit rate limits.

**Cost and time.** The baseline plus v1 costs about $0.50–1.50 in total and takes roughly 15–30 minutes.

**Required live service.** The only live service is the OpenAI API. Icarus Verilog and the MCP server run locally. To run without any API key, use a local model in LM Studio with `--provider lmstudio`; the README section "Checking this project without an API key" covers it.

**Where results go.** Each run writes to `eval/results/<tag>/`:

- `trials.jsonl`: one line per trial, with PASS/FAIL, the reasons, cost, tokens and time,
- `summary.md` and `summary.json`: the metrics,
- `runs/<run_id>/trace.jsonl`: the full trace of every model call, tool call and approval.

**Repeatability.** Every trial starts from a fresh copy of the case workspace, with a new action log and an empty memory. The cases are versioned in `cases/`; `python cases/build_cases.py` regenerates them from one spec file.

**Harness check without a key.** `python -m eval.run_eval --system agent_v1 --provider oracle --k 1` runs a SIMULATED stand-in model. It is not a model result.
