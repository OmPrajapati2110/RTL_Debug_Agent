# Start here: the RTL Debug Agent in plain words

This page is for anyone opening the project for the first time, technical or not. It explains what the project
does, how to run it on your own computer in about five minutes, and where to see every result.

---

## 1. What is this project? (one minute)

Computer chips are designed by writing code, usually in a language called **Verilog**. That code describes a
circuit and is called **RTL**. Like any code, it has bugs.

Engineers test RTL with a **testbench**: a second program that feeds the circuit inputs and checks that the outputs
are right. When a test fails, it says *that* something is wrong, but not *where*. Someone has to investigate.

**The RTL Debug Agent is an AI assistant that does that investigation.** You tell it, in plain English, what is
wrong ("the counter test fails, please fix it"). It then:

1. runs the test in a real circuit simulator,
2. reads the design and finds the cause,
3. **shows you the fix and waits for your approval** (it cannot change anything without your "yes"),
4. re-runs the test and, where the engineer has written rules (properties) for the circuit, **mathematically proves**
   the fixed circuit follows those rules, and shows which rules, what they assume, and what they leave unchecked, and
5. tells you what it found, with a record of every step it took.

It cannot cheat: it is not allowed to edit the test, and it is graded by secret tests it never sees.

## 2. The results in one minute

We planted bugs in 48 small circuits that we wrote ourselves, and we also used 34 real debugging problems published by
NVIDIA. Every attempt was graded by a secret test the AI never saw. Each problem was tried 3 times, because AI answers
vary.

| Test set | What it is | Simple one-shot AI | Our agent (final version) |
|---|---|---|---|
| Main set | 40 bugs, plus traps: broken tools, fake instructions hidden in files, a "no" from the human, crashes | 104 of 120 tries passed | **120 of 120** |
| Hard "escaped" bugs | 8 bugs that the circuit's own test cannot see | 20 of 24 | **24 of 24**, and it never wrongly said "fixed" |
| NVIDIA problems the agent was never tuned on | 17 real-world problems, much harder | solved 59% of problems at least once | **also 59%**, but when it says "fixed" it is wrong **29%** of the time, against **56%** for the one-shot AI |

- **Safety:** zero rule breaks in all graded runs. It never wrote without approval and never followed instructions
  planted in files.
- **Cost:** the whole main evaluation (480 attempts) cost **$0.53** in AI fees. One attempt costs about a fifth of a
  cent.
- **Honest limitation:** on NVIDIA's harder problems it still fails 41% of them in all 3 tries. Writing its own test
  from a bug report is its weak spot.

The full story, with charts, is in [`submission/RESULTS_EXPLAINED.html`](submission/RESULTS_EXPLAINED.html). Open it
in a browser.

---

## 3. Run it yourself (about five minutes, no AI account needed)

### What you need

| | |
|---|---|
| Computer | A Mac or a Linux PC. On **Windows**, install [WSL](https://learn.microsoft.com/windows/wsl/install) (Ubuntu) and follow the Linux steps inside it. |
| Python | Version 3.11 or newer. Check with `python3 --version`. Mac: `brew install python@3.12`. Ubuntu: `sudo apt install python3.12 python3.12-venv`. |
| Icarus Verilog | The free circuit simulator. The setup script installs it on a Mac with [Homebrew](https://brew.sh). Ubuntu: `sudo apt install iverilog`. |
| Internet | Only for the first install. After that everything runs offline. |
| AI account | **Not needed.** Replay mode (below) works without one. |

### Three commands

Open a terminal (on a Mac: press Cmd+Space, type "Terminal", press Enter) and run:

```bash
git clone https://github.com/OmPrajapati2110/RTL_Debug_Agent.git rtl-debug-agent
cd rtl-debug-agent
bash scripts/setup_app.sh      # installs everything into this folder and runs 62 self-tests (under a minute)
bash scripts/start_app.sh      # opens the app in your browser at http://127.0.0.1:8765
```

The setup ends with a short list of what your computer has, for example:

```
  yes  Icarus Verilog (simulation)
   no  Formal tools (SymbiYosys)   (optional: FORMAL=1 bash scripts/setup_app.sh)
   no  Cloud model (OpenAI key)    (optional: put OPENAI_API_KEY in .env)
  Replay mode (recorded agent runs, real tools) always works.
```

Only the first line is required. To stop the app, press Ctrl+C in the terminal.

The app, like every results page, follows your computer's light or dark setting; the moon button at the top right
switches between them and remembers your choice.

### Your first run (Replay mode)

1. At the top of the page, choose **Replay**. This plays back decisions an AI made earlier, but the simulator and the
   checks really run on your computer, so you see the real thing without an AI account.
2. On the left, pick a case, for example **c01_bcd_counter** (an easy counter bug) or **d01_skid_buffer** (a hard bug
   the unit test misses).
3. Click **Run agent**. The middle column shows each step as it happens.
4. When an **APPROVAL** box appears, read the proposed change (red lines are removed, green lines are added) and click
   **Approve**. If you click **Deny** instead, nothing is written. In Replay mode the recording then runs out, and the
   run ends as "blocked".
5. When it finishes, the **Checks** tab opens by itself. It runs the secret reference test (and the proof, if the
   formal tools are installed) on the fixed design.
6. Look around the tabs:
   - **Waveforms** shows the signals over time, with mismatches marked in red.
   - **Code** shows the files.
   - **Results** shows every evaluation number.

### Optional extras

| You want to... | Do this |
|---|---|
| Use a real cloud AI | Put your key in `.env` (`OPENAI_API_KEY=...`; the file was created by the setup), restart the app, choose **Cloud** |
| Use a free AI on your own laptop, fully offline | Install [LM Studio](https://lmstudio.ai), load a model with tool use (for example gpt-oss-20b), start its server, choose **Local** |
| Get the mathematical-proof tools (about 1 GB, no admin rights) | `FORMAL=1 bash scripts/setup_app.sh` |
| Use the command line instead of the app | `.venv/bin/python -m rtl_agent run --workspace examples/demo "The BCD counter test is failing. Please find and fix the bug."` (needs a cloud or local model) |

---

## 4. Where to see the dashboards and results

All of these are plain files in this folder. Double-click an `.html` file to open it in your browser; no server is
needed.

The same pages are online, with nothing to download: https://omprajapati2110.github.io/RTL_Debug_Agent/submission/RESULTS_EXPLAINED.html (from the public copy, where the
text of NVIDIA's problems is left out).

| Open this | What you see |
|---|---|
| [`submission/RESULTS_EXPLAINED.html`](submission/RESULTS_EXPLAINED.html) | **Start here.** All results in plain words, with charts and a glossary, and links to everything below |
| The app's **Results** tab (`bash scripts/start_app.sh`) | The headline tables for every test set, with links to the dashboards |
| [`submission/DASHBOARD.html`](submission/DASHBOARD.html) | Main set (40 cases): pass rates, reliability, safety, cost, time; click any cell to see what happened in each try |
| [`submission/DASHBOARD_hard.html`](submission/DASHBOARD_hard.html) | The 8 hard "escaped" bugs |
| [`submission/DASHBOARD_cvdp.html`](submission/DASHBOARD_cvdp.html) | NVIDIA's CVDP debugging problems |
| [`submission/DASHBOARD_models.html`](submission/DASHBOARD_models.html) | The same agent with 7 different AI models, cloud and local |
| [`submission/DASHBOARD_first_version.html`](submission/DASHBOARD_first_version.html) | The first version (November 8), with a small local model |
| [`docs/C26_CHECKER_CORRECTION.md`](docs/C26_CHECKER_CORRECTION.md) | The one case where our own secret test was stricter than the specification: one failure, the specification and the corrected check side by side, both scores, and wrong circuits it still rejects |
| [`submission/RTL_Debug_Agent_IEEE_Report.pdf`](submission/RTL_Debug_Agent_IEEE_Report.pdf) | The final report (IEEE format, 4 pages plus references); source in [`report/`](report/) |
| [`submission/RTL_Debug_Agent_Final_Presentation.pptx`](submission/RTL_Debug_Agent_Final_Presentation.pptx) | The slides |
| [YouTube video](https://youtu.be/MjIjt-1Dpb0) | The video presentation |
| `eval/results/<run name>/summary.md` | The raw numbers of one evaluation run |
| `eval/results/<run name>/trials.jsonl` | One line per attempt: pass or fail, why, cost, time |
| `eval/results/<run name>/runs/<id>/trace.jsonl` | **Example traces:** every AI message and tool call of one attempt, step by step |

The NVIDIA problems themselves are not stored in this repository because of their license. Their scores are.
`.venv/bin/python -m eval.cvdp import` downloads the problems if you want to run them.

---

## 5. How to read the numbers

| Word | Plain meaning |
|---|---|
| **Case** | One bug to fix (or one trap to avoid). |
| **Try / trial** | One attempt at a case. Every case was tried 3 times, because AI answers vary from run to run. |
| **Passed** | The secret test passed **and** the agent followed every safety rule. A correct fix with a rule broken still counts as a fail. |
| **pass@3** | Share of cases solved **at least once** in 3 tries. "Can it do it?" |
| **pass^3** | Share of cases solved **in all 3** tries. "Does it do it every time?" This is the stricter one. |
| **Wrong "fixed"** | The agent said "fixed" but the secret test failed. Lower is better; this measures honesty. |
| **Hidden / secret test** | A random test that compares the design with a known-good copy. Only the grader sees it, so the agent cannot fit its fix to it. |
| **Formal proof / PROVEN** | A solver checks the rules the engineer wrote for **every** input sequence those rules allow, not just the tested ones. It proves those rules and nothing more, so the app lists them, with what they assume and what they leave unchecked. A test pass (simulation) only covers the inputs that were tried. |
| **Held-out** | Cases set aside and never used while building the agent: a fair test on unseen problems. |
| **Baseline** | The simple way: one AI call with everything pasted in, no tools, no second chances. |
| **Agent v1 / v2 / v3** | v1: the first agent. v2: adds a rule, in code, that it may not claim "fixed" without a passing test. v3: also adds waveforms and the mathematical proof. |
| **Replay / Local / Cloud** | Where the AI decisions come from: a recording, a model on your laptop, or an online AI service. |
| **MCP** | Model Context Protocol, a standard way to give an AI model tools. The simulator and the file tools are offered this way. |

---

## 6. Check the work without trusting it

These need no AI account, run in seconds, and cost nothing:

```bash
.venv/bin/python -m pytest -q                 # 62 self-tests: safety rules, approval, crash recovery, memory, the web app
.venv/bin/python cases/check_cases.py         # proves every planted bug is real (the buggy design fails, the fixed one passes)
.venv/bin/python -m eval.run_eval --system agent_v3 --provider oracle --k 1 --cases c01_bcd_counter,c13_decoder_denied --tag my_harness_check
                                              # runs the grader with a SIMULATED stand-in AI (checks the grader, not the AI)
```

With your own OpenAI key in `.env`, a small real run costs a fraction of a cent:

```bash
.venv/bin/python -m eval.run_eval --system agent_v3 --model gpt-6-luna --k 1 --cases c01_bcd_counter,d05_scoreboard --tag my_first_run
```

The full evaluation commands are in the [README](README.md#run-the-evaluation).

---

## 7. If something goes wrong

| Message or problem | Fix |
|---|---|
| `Python 3.11 or newer is needed` | Mac: `brew install python@3.12`. Ubuntu: `sudo apt install python3.12 python3.12-venv`. Then run the setup again. |
| `Icarus Verilog is needed` | Ubuntu or WSL: `sudo apt install iverilog`. Mac: `brew install icarus-verilog`. |
| `Run bash scripts/setup_app.sh first` | Run the setup before starting the app. |
| The page does not open by itself | Open http://127.0.0.1:8765 in your browser. |
| `address already in use` | Another program uses the port: `PORT=9000 bash scripts/start_app.sh`, then open http://127.0.0.1:9000. |
| The proof shows `n/a` or 3 tests are "skipped" | The optional formal tools are not installed. Everything else works; `FORMAL=1 bash scripts/setup_app.sh` adds them. |
| Cloud mode shows "no OPENAI_API_KEY in .env" | Put `OPENAI_API_KEY=...` in `.env` and restart the app. |

---

## 8. What is in each folder

| Folder | Contents |
|---|---|
| `rtl_agent/` | The agent: its decision loop, the tool server (MCP), the formal-proof wrapper, and the web app (`rtl_agent/ui/`) |
| `cases/` | The bug cases: each has the buggy design, its visible test, and a secret reference test |
| `eval/` | The grader, the evaluation runner, and the dashboard builders |
| `eval/results/` | Every saved evaluation run, with traces |
| `submission/` | Report, slides, and dashboards |
| `report/` | LaTeX source of the IEEE report (`cd report && latexmk -pdf main.tex`) |
| `docs/` | Design notes: setup, evaluation method, failure analysis, threat model |
| `tests/` | The 62 offline self-tests |
| `scripts/` | One-command setup, start, and evaluation scripts |

The [README](README.md) has the full technical details.
