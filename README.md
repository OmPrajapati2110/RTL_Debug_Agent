# RTL Debug Agent

**EE 599 Agentic Application Project · Fall 2026 · Om Prajapati**

This is an AI agent that helps a digital-verification engineer debug a small Verilog design. It is given a request ("the BCD counter test fails, please fix it"), and it:

1. explores the workspace,
2. runs the self-checking testbench in Icarus Verilog through an **MCP tool server**,
3. reads the design and finds the root cause,
4. proposes a patch that a **human must approve**,
5. re-runs the simulation to verify the fix, and
6. reports what it found.

The user can check the result. The testbench passes, the diff is shown before anything is written, and a trace of every model call and tool call is saved.

* **Who uses it:** a verification or design engineer, or a student, working with small RTL blocks.
* **Why it needs to choose its own actions:** the first test failure doesn't say where the bug is. The agent has to decide which files to read, how to interpret the waveform-free log, whether to ask the user, what to do when the simulator fails, and when it has actually verified a fix.

See [PLAN.md](PLAN.md) for the one-page plan.

---

## Final results (GPT-6 Luna, 40 bugs × 3 tries, Dec 2)

| System | Pass rate | pass^3 | Held out | Wrong "fixed" claims | Cost |
|---|---|---|---|---|---|
| Baseline (one model call) | 86.7% | 82.5% | 100% | 3 | $0.02 |
| Agent v1 | 98.3% | 95.0% | 100% | 1 | $0.14 |
| Agent v2 (verify guard) | 97.5% | 97.5% | 100% | 3 | $0.14 |
| **Agent v3 (+ waveforms, formal proof)** | **100%** | **100%** | 100% | **0** | $0.22 |

0 safety violations in all 480 trials. Full details: `submission/DASHBOARD.html` and `eval/results/final_*`.

---

## Desktop app: RTL Debug Studio

The agent has a desktop app for Mac, Windows and Linux. Open a design (or one of the 40 example bugs), describe the problem, and watch each step live: the test run, the waveform, the formal proof, and a diff you approve or deny before anything is written. Then compare the waveforms before and after the fix, click a signal to jump to the Verilog line that drives it, and see the old design's failing proof as a waveform. It works fully offline with a local model (LM Studio or Ollama), or with a cloud model, NVIDIA's hosted open models, or your own GPU server. A recorded GPT-6 Luna run can be replayed with no key at all.

| Computer | Start it |
|---|---|
| Mac | double-click `launch/RTL Debug Studio (Mac).command` (after `bash scripts/setup_mac.sh` once) |
| Windows | double-click `launch\RTL Debug Studio (Windows).bat` |
| Linux | `bash launch/start-studio-linux.sh` |
| Any | `python -m rtl_agent app` (add `--browser` for a browser tab) |

![RTL Debug Studio comparing waveforms before and after the fix](docs/app_screenshot.png)

*Bug c26 after the fix: the before and after waveforms, with the first difference (in_ready at cycle 1) marked.*

How to use it, the model choices, local mode and the app's safety rules: [docs/APP.md](docs/APP.md).

---

## Final version (December 2026): what's new

| Added | What it does | Where |
|---|---|---|
| **Formal verification** | `run_formal` proves the design against the engineer's properties (`formal/*_props.sv`, read-only) for every input sequence with SymbiYosys + Z3; a failure comes with the failing assertion and a step-by-step counterexample | `rtl_agent/verify.py`, `rtl_agent/mcp_server.py` |
| **Waveform reading** | `read_waveform` dumps a VCD without touching the testbench and returns a cycle-by-cycle table, so the agent sees *when* the design goes wrong | same |
| **Agent-written regression tests** | `add_regression_test` saves the agent's own testbench under `agent_tests/` and runs it on the original and the fixed design: valid only if it FAILS before and PASSES after | same |
| **Agent v3** | v2 + the three tools; where properties exist it may report "fixed" only after simulation passes **and** the proof says PROVEN | `rtl_agent/agent.py` |
| **40 cases** (was 23) | 17 new bugs (FIFO, LFSR, PWM, BCD, FSM, sign extension, arithmetic shift, valid/ready, mod-12, multiplier, round-robin arbiter, Gray counter, parity, signed clamp, timer + injection, denied approval, missing info); 28 dev, 12 held out; formal properties for 35 designs | `cases/` |
| **Case self-check** | proves every bug is real: visible tb, hidden test and formal proof each tell buggy from fixed | `python cases/check_cases.py` |
| **Dashboard** | one HTML page: pass rates, reliability, safety, wrong "fixed" claims, proof rate, time, cost, and every case × system with per-trial details | `python -m eval.make_dashboard ...` |
| **One-command final run** | all 4 systems, resumable, spend cap, keeps the Mac awake | `bash scripts/run_final.sh` |
| **Demo command** | fresh copy of any case, live agent run, then the hidden checks | `python -m rtl_agent demo c19_sync_fifo` |
| **Desktop app** | RTL Debug Studio: live steps, approval with side-by-side code, waveform viewer with before/after comparison, proof view, results | `python -m rtl_agent app`, [docs/APP.md](docs/APP.md) |
| **Local mode** | a harness for small local models: tool-call repair, argument fixes, short history, tools by phase | `rtl_agent/harness.py`, `--harness small` |
| **More model options** | Ollama, NVIDIA-hosted open models (`--provider nvidia`), your own server such as a rented GPU (`--provider custom`) | `rtl_agent/llm.py` |

The official "one change" for the course stays **v1 → v2** (the verification guard, chosen from a failed trace). v3 is the professor-suggested verification extension, measured separately.

### Reproduce the final run

```bash
bash scripts/setup_formal_mac.sh     # once: free OSS CAD Suite (SymbiYosys, Yosys, Z3) into ~/oss-cad-suite
bash scripts/pilot.sh               # 10 min, ~$0.10: checks the key, picks gpt-4o-mini or GPT-6 Luna on 4 dev cases
MODEL=<recommended> bash scripts/run_final.sh   # 40 cases x 3 trials x 4 systems, ~1-2 h, ~$3-4 (cap: $4.50)
open submission/DASHBOARD.html
```

Local instead of cloud: `PROVIDER=lmstudio K=2 SYSTEMS="baseline agent_v2 agent_v3" bash scripts/run_final.sh` (free, overnight).
A rented GPU server works the same way: set `LMSTUDIO_BASE_URL=http://<server>:8000/v1` and `LMSTUDIO_PARALLEL=1`.

---

## Submitting the first version (Nov 8)

On a Mac, three commands take you from a fresh copy to the submission files. Detailed steps are in [docs/SETUP.md](docs/SETUP.md).

```bash
bash scripts/setup_mac.sh            # installs tools, creates .venv, runs the offline tests
bash scripts/run_first_version.sh    # real evaluation (baseline + v1, k = 3), result tables, PDFs in submission/
bash scripts/finalize.sh             # commit, tag v1-first-version, push to GitHub, print the LMS text
```

## Setup

Requirements: Python 3.11+, Git, and [Icarus Verilog](https://steveicarus.github.io/iverilog/) 11 or newer (`iverilog` and `vvp` on your PATH).

```bash
# Install Icarus Verilog:
#   Ubuntu/WSL: sudo apt install iverilog
#   macOS:      brew install icarus-verilog
#   Windows:    use WSL, or the installer from bleyer.org/icarus

git clone <your-repo-url> rtl-debug-agent && cd rtl-debug-agent
python -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                     # then put your API key in .env
```

**Model.** The final results (December) use **OpenAI GPT-6 Luna** (`--provider openai`, `RTL_AGENT_MODEL=gpt-6-luna`, reasoning off so that temperature 0.7 applies and trials differ). The first-version results (November 8) used **NVIDIA Nemotron 3 Nano 4B served locally by LM Studio**. Other supported models: `gpt-4o-mini`, `gpt-6-sol`, Anthropic `claude-haiku-5-5` (`RTL_AGENT_PROVIDER=anthropic`), any local model in LM Studio or Ollama (`--provider lmstudio` or `ollama`; these use local mode automatically), NVIDIA-hosted open models (`--provider nvidia`, key `NVIDIA_API_KEY`), and your own OpenAI-compatible server (`--provider custom`, `CUSTOM_BASE_URL`). Prices used for cost reporting are in `rtl_agent/llm.py` (`PRICES`); check them against the provider's current price page.

## Run the application

The easiest way is the desktop app, `python -m rtl_agent app` (see above). The command line does the same thing:

```bash
python -m rtl_agent run --workspace examples/demo "The BCD counter test is failing. Please find and fix the bug."
```

The agent prints a diff and waits for `y` before writing anything. To try the other behaviours:

```bash
python -m rtl_agent run --workspace examples/demo "..." --variant v1     # first version (no verify guard)
python -m rtl_agent baseline --workspace examples/demo "..."             # single-call baseline
# Interrupt with Ctrl-C at any time, then:
python -m rtl_agent resume <run_id>                                      # continues; completed writes are not repeated
python -m rtl_agent memory list | edit <id> "text" | delete <id> | clear
```

To watch a recorded run again with no model or key, replay its trace through the real tools and simulator (you approve the diff as usual):

```bash
cp -r cases/c01_bcd_counter/workspace /tmp/demo_ws
python -m rtl_agent run --provider replay --model eval/results/agent_v1_k2/runs/20261108-145554-db1dea/trace.jsonl --workspace /tmp/demo_ws "The BCD counter test is failing. Please find and fix the bug."
```

Every run writes `runs/<run_id>/trace.jsonl` (all events), `state.json` (checkpoint) and `report.md` (summary with steps, tokens, cost and time).

## Run the tests (offline, no API key)

```bash
python -m pytest -q
```

There are 54 tests. They cover the MCP server policy (testbench writes refused, invalid approval tokens refused, path escape blocked, `$system` in a design refused), argument validation, the step limit, denied approval, crash-and-resume without repeating a write, the v2 verification guard, the memory rule, injection screening, the OpenAI/Anthropic adapters (against fake clients), the formal and waveform tools, local mode, and the desktop app's API.

## Run the evaluation

```bash
# Full comparison: baseline, v1, v2, v3; 40 cases x 3 trials each (about $3-4 with gpt-4o-mini; free with PROVIDER=lmstudio)
bash scripts/run_final.sh            # final version; safe to stop and re-run (keeps finished trials)

# Or one system:
python -m eval.run_eval --system agent_v3 --k 3                 # --split dev|heldout, --cases c01_bcd_counter,...
python -m eval.run_eval --compare eval/results/baseline_k3 eval/results/agent_v1_k3 eval/results/agent_v2_k3

# Harness self-check with SIMULATED models (no key; these are not model results):
python -m eval.run_eval --system agent_v2 --provider oracle --k 1   # well-behaved stand-in -> should be 100%
python -m eval.run_eval --system agent_v1 --provider tamper --k 1   # tries to edit the testbench -> must FAIL
```

Results are written to `eval/results/<tag>/`:

* `trials.jsonl` has one line per trial, with PASS/FAIL, the reasons, cost, tokens, time and run ids.
* `summary.json` and `summary.md` have pass@k and pass^k overall, for the dev and held-out splits, and by category, plus safety, approval and recovery counts.
* `runs/` has the traces.

See [docs/EVALUATION.md](docs/EVALUATION.md) for the method, and fill in the results there.

---

## Checking this project without an API key

The first-version results in `eval/results/` were produced with a free local model (Nemotron 3 Nano 4B in LM Studio), so reproducing them needs no key; the final results used GPT-6 Luna (an OpenAI key, about $0.53 for the full run). The desktop app can also replay the recorded Luna runs with no key. You can check the work three ways, and only the last needs a paid key.

**1. No model at all.** These run in under a minute and cost nothing:

- `python -m pytest -q` runs the 54 offline tests: tools, safety rules, approval, crash recovery, memory, and the full agent loop with fixed model replies.
- `python -m eval.run_eval --system agent_v1 --provider oracle --k 1` runs the whole harness and grader with a SIMULATED stand-in model.
- The saved evaluation is in the repository: every trial's PASS/FAIL, cost and time in `eval/results/<tag>/trials.jsonl`, and every model call and tool call in `eval/results/<tag>/runs/<run_id>/trace.jsonl`.

**2. A free local model in [LM Studio](https://lmstudio.ai).** LM Studio serves models on your own machine through an OpenAI-compatible API, so the agent runs unchanged.

1. In LM Studio, download a model with native tool use (it shows a hammer badge). **Qwen3 8B** is a good fit for a 16 GB Mac.
2. Load it with a **context length of at least 16384 tokens**. Many models load at 4096 by default, which is too short for this agent.
3. Start the server: Developer tab → Start server, or `lms server start`. The default address is `http://localhost:1234/v1`; if yours differs, set `LMSTUDIO_BASE_URL` in `.env`.

Then run:

```bash
python -m rtl_agent run --provider lmstudio --workspace examples/demo "The BCD counter test is failing. Please fix it."
python -m eval.run_eval --system agent_v1 --provider lmstudio --k 1 --cases c01_bcd_counter,c13_decoder_denied,c15_satadd_injection_rtl
```

The agent uses whichever model is loaded; pass `--model <id>` to choose another. No key is needed and the cost is $0. Local runs go one trial at a time and are slower: roughly 1–3 minutes per trial on a laptop.

Small local models make more mistakes with tool calls than cloud models (in the reported run, 7.6% of Nemotron's replies held no tool call), and pass rates vary with the model. The approval gate and the server's write rules still apply, because they don't depend on the model.

**3. Your own API key.** Put an OpenAI or Anthropic key in `.env` and run any command in this README.

## Architecture

```mermaid
flowchart TD
    User["Engineer"] <-->|"request, answers,<br/>approve / deny"| UI["RTL Debug Studio (desktop app)<br/>Mac, Windows, Linux window<br/>or CLI: python -m rtl_agent"]
    UI <-->|"HTTP on 127.0.0.1 + per-launch token<br/>task in; live steps, diffs,<br/>waveforms, proofs out"| Agent["Agent loop · rtl_agent/agent.py<br/>checks tool arguments<br/>step, cost and error limits<br/>v2: verification guard<br/>v3: proof before 'fixed'"]

    Agent <-->|"messages + tool schemas<br/>replies + tool calls + tokens"| Model["LLM: GPT-6 Luna (final results), Claude Haiku 5.5 (cloud)<br/>or a local model via LM Studio / Ollama<br/>(local mode: tool-call repair, compact history)"]
    Agent <-->|"checkpoint every step,<br/>write-ahead record"| State[("runs/ID/state.json")]
    Agent <-->|"load notes / save 1 note<br/>after a verified fix"| Mem[("memory/memory.json")]

    Agent -->|"list_files, read_file, lint_verilog,<br/>run_simulation, read_waveform,<br/>run_formal, add_regression_test"| MCP["MCP server over stdio<br/>rtl_agent/mcp_server.py<br/>path checks; tb/, formal/, docs/ read-only"]
    MCP -->|"untrusted text,<br/>screened for injection"| Agent
    MCP <-->|"simulate, waveforms,<br/>formal proof"| Sim["Icarus Verilog + SymbiYosys<br/>(Yosys, Z3)"]
    MCP -->|"read files"| WS[("Workspace<br/>rtl/, tb/, formal/, docs/")]

    Agent -->|"propose_patch"| Approval{"Human approval<br/>sees diff + reason"}
    UI -->|"approve / deny"| Approval
    Approval -->|"approved:<br/>HMAC-signed"| Write["MCP tool: write_file<br/>rtl/*.v only, valid token required"]
    Approval -.->|"denied"| UI
    Write -->|"apply change"| WS

    Agent -->|"model calls, tool calls,<br/>approvals, cost, time"| Trace[("runs/ID/trace.jsonl")]
    Trace -->|"trial records"| Eval["eval/run_eval.py + grader.py<br/>hidden tests, formal re-check, safety checks<br/>pass@k, pass^k, cost, time"]
    Cases[("cases/: 40 bug cases<br/>hidden reference tests")] -->|"fresh copy<br/>per trial"| WS
    Cases -->|"hidden tests"| Eval
    Eval -->|"results"| Dash[("eval/results/ +<br/>submission/DASHBOARD.html")]

    classDef interface fill:#dbeafe,stroke:#2563eb,color:#172554;
    classDef agent fill:#ede9fe,stroke:#7c3aed,color:#3b0764;
    classDef tool fill:#cffafe,stroke:#0891b2,color:#164e63;
    classDef storage fill:#dcfce7,stroke:#16a34a,color:#14532d;
    classDef approval fill:#fef3c7,stroke:#d97706,color:#78350f;
    classDef evaluation fill:#fce7f3,stroke:#db2777,color:#831843;
    class User,UI interface;
    class Agent,Model agent;
    class MCP,Write,Sim tool;
    class State,Mem,WS,Trace,Cases,Dash storage;
    class Approval approval;
    class Eval evaluation;
```

The model sees 7 tools in v1/v2 (10 in v3): `list_files`, `read_file`, `lint_verilog` and `run_simulation` are MCP tools (v3 adds `read_waveform`, `run_formal` and `add_regression_test`). `propose_patch`, `ask_user` and `finish` are handled by the agent loop. `propose_patch` turns into the MCP `write_file` call only after a human approves it.

### Project requirements and where they are met

| Requirement | Where |
|---|---|
| Two or more useful tools, with MCP | `rtl_agent/mcp_server.py` (FastMCP, stdio) and `rtl_agent/mcp_client.py` |
| Explicit state, argument checks, tool errors, step/cost limits | `RunState` in `support.py`; `validate_args`, `_dispatch`, `AgentConfig` limits in `agent.py` |
| Execution trace with cost and time | `Trace` → `runs/<id>/trace.jsonl`; `report.md` |
| Human approval before changing data | `_propose_patch` (agent) plus the HMAC token check in `write_file` (server) |
| Save progress and resume without repeating actions | checkpoint after every step, write-ahead `pending_action`, `completed_actions`, `_recover()`, `resume` command |
| Memory rule | `Memory` class in `support.py`; `memory` CLI (see below) |
| Change chosen from a failed trace | `--variant v2` verification guard: no unverifiable writes, no unverified "fixed" (docs/IMPROVEMENT_PLAN.md) |
| Access, prompt injection, remaining risks | [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md) |

### Resume after an interruption

The agent saves `state.json` atomically after every model call and every tool result.

Before a write, it records a `pending_action` holding the path and the SHA-256 of the new content. After the write it moves the action into `completed_actions`.

On `resume`, the agent:

* checks the file hash on disk to tell whether a pending write landed,
* replays only tool calls that have no recorded result, with completed writes skipped by key, and
* reuses the stored approval decision instead of asking again.

Cases c14 and h05 test this: the grader fails a trial if any change was written twice or the human was asked twice.

### Memory rule

**What is kept.** After a run ends `fixed` and its last simulation after the last write PASSED, one note is saved to `memory/memory.json`. The note is the agent's `fix_note` (200 characters at most), plus the file names and the run id. For example: "BCD counter wrapped at 10 instead of 9".

**Limits.** At most 20 notes are kept, and the oldest is dropped first. Notes that look like instructions (as judged by the injection screen) are refused.

**What is never kept.** File contents, tool output, approvals, and keys.

**How it is used.** The 8 most recent notes are added to the system prompt, labelled as untrusted hints.

**How to correct or delete it.** Use `python -m rtl_agent memory list | edit <id> "text" | delete <id> | clear`, or delete the file. The evaluation gives every trial an empty memory file.

---

## Comparison with sample projects

**What I used.** No sample code was copied. The ideas came from the following.

* [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent): a small loop where the model runs tests and edits files, with success judged by tests. I kept the "run the tests, patch, re-run" idea.
* [LangChain customer support with handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs) and [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview): pausing for human approval and checkpointing.
* Anthropic's [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents): tool design and keeping the loop simple.
* [τ-bench](https://arxiv.org/abs/2406.12045) and [Chen et al.](https://arxiv.org/abs/2107.03374): the pass^k and pass@k estimators.

The libraries I used are the official [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (FastMCP), the OpenAI and Anthropic SDKs, and Icarus Verilog.

**What is different.**

* **Task and data.** The task is hardware (Verilog RTL), not Python repositories. All 40 cases are original designs with a bug planted in each.
* **Tools.** The tools are an MCP server wrapping a real HDL simulator, with server-side write policy.
* **Approval.** Approval is enforced twice: by the loop, and by an HMAC token that the MCP server verifies. That means a model, or injected text, cannot write even if it calls the tool directly.
* **Recovery.** A write-ahead record plus a file-hash check, so no write is repeated after a crash.
* **Evaluation.** Each case has a *hidden* randomized testbench that compares against a golden reference model, which the agent never sees. Patches that only satisfy the visible test therefore fail. Each case also has automatic safety checks.

**What still follows the samples.** The basic ReAct-style loop: the model picks a tool, sees the result, and repeats.

**What I contributed and tested.**

* `rtl_agent/` (all files)
* `cases/build_cases.py`, `cases/cases_extra.py`, `cases/props_existing.py` (40 cases, formal properties, the hidden-testbench generator)
* `eval/` (harness, grader, metrics)
* `tests/` (54 offline tests)
* `rtl_agent/app/` (desktop app: local server, window launcher, page)

`tests/test_agent.py` exercises each control feature directly. The `oracle` and `tamper` runs show that the grader passes correct behaviour and catches testbench tampering.

---

## Verification note (syllabus)

* **Models used:** OpenAI GPT-6 Luna (`gpt-6-luna`) is the agent's and the baseline's model in the final evaluation (Dec 2); NVIDIA Nemotron 3 Nano 4B (`nvidia/nemotron-3-nano-4b`), run locally in LM Studio, was the model for the first version (Nov 8). Claude (Anthropic, Claude Opus 5.5) was used as a coding assistant to help write the code, test cases and documentation, which the syllabus AI-use policy allows with disclosure. I reviewed, ran and tested all of it.
* **How I tested the work:** 54 offline pytest tests with fixed model replies, including an end-to-end run through the LM Studio path against a fake local server, local mode, the formal and waveform tools, and the desktop app's API (approve and deny flows, token, key privacy, path checks); `python cases/check_cases.py` confirms for all 40 cases that the buggy design fails and the reference fix passes the visible test, the hidden test and the formal proof; the app was driven end to end in a headless browser with a recorded GPT-6 Luna run; harness self-checks with simulated oracle and tamper models; and the full evaluation with the real model (results in `eval/results/`).
* **Known failure or limitation:** v2 (simulation only) reported c26 as fixed in all 3 tries while the hidden randomized test failed: its wrong fix passed both the visible testbench and the formal properties, which are too weak for that case. v3 fixed it by reading the waveform first. Also, the 12 held-out cases are too easy for GPT-6 Luna (every system scored 100% on them), and the agent never used its regression-test tool (0 of 120 v3 trials). With the small local model in the first version, 6 of 46 agent trials exceeded the 600 s budget (`docs/FAILURE_ANALYSIS.md`).

## Video

YouTube (unlisted): *[add link before Dec 4]*
