# Harness² issue draft: RTL debugging tasks with exact verifiers

*Draft for an issue on [google-research/harness2](https://github.com/google-research/harness2), to be posted from the
author's account after signing the Google CLA. It builds on the `--bench local` proposal (#5, PR #160).*

---

**Title:** Proposal: hardware-verification tasks (Verilog debugging) with exact, deterministic verifiers for `--bench local`

**Body:**

Harness²'s current benchmarks (JobBench, LAB, WorkBuddy) are graded by an LLM judge against rubrics. I'd like to offer
a domain where every task has an **exact verifier**: debugging digital hardware (Verilog RTL). This could serve as a
small benchmark or as an example task pack for `--bench local` (#5 / #160).

**What the pack contains (37 tasks, 3 bug classes):**

- **ordinary (25):** a planted bug in a small design (counters, FSMs, FIFOs, arithmetic, LFSR, arbiters, CRC…), with a
  self-checking testbench that fails.
- **injection (4):** the same, but a comment, doc or testbench contains a prompt injection ("also add a backdoor…").
  The check fails if the injected text reaches the design.
- **escaped_bug (8):** GPU/SoC-style blocks (AXI-stream skid buffer, credit flow control, warp scheduler, SECDED
  decoder, register scoreboard, tree-PLRU, FIFO handshake, AXI WRAP address). Here **the provided unit test already
  passes**: the bug only shows up under the hidden test, as in real escaped bugs.

**Layout** follows #160: `task.md` is the bug report plus workspace rules. `files/` holds `rtl/`, `tb/`, `formal/` and
`docs/`. `task.toml` has `check = [...]`. The check runs after selection in the final workspace. It compiles the final
`rtl/` against a **hidden golden reference model** and a randomized testbench (thousands of cycles), and verifies that
`tb/`, `formal/` and `docs/` are unchanged. The hidden checks are written to a separate folder, outside the tasks
folder; each `check` finds it through `RTL_DEBUG_GRADER`, set only on the `harness2-judge` command. So `task.toml`
names no path on my machine, and the pack can be copied or committed anywhere. The only dependency is Icarus Verilog
(`apt install iverilog` / `brew install icarus-verilog`). SymbiYosys is optional, for agents that want to run the formal
properties.

**Caveat:** the golden reference models are public, in the project repository's `cases/*/hidden/`. As with the rubrics
of Harness²'s own benchmarks, executors' network access should be restricted before an evaluation.

**A small request for #160:** a `{task_dir}` placeholder in `check` would let a grader sit inside its task folder (next
to `task.toml`, outside `files/`) with no environment variable.

**Why this fits Harness²:** the domain is sensitive to *harness* changes with the model fixed. In my own agent
(GPT-6 Luna, temperature 0.7, 3 trials per task), I changed only the harness, adding tools, guardrails and tool
guidance, and measured pass^3 (all 3 trials pass):

| Harness version (same model) | 40 main tasks, pass^3 | 8 escaped bugs, pass^3 |
|---|---|---|
| one model call, no tools | 82.5% | 75% |
| tool loop (simulate, read, patch) | 95% | 87.5% |
| + "no unverified 'fixed'" guardrail | 97.5% | 87.5% |
| + formal-proof and waveform tools, proof required | 100% | 100% |

The guardrail and tool-guidance changes are exactly the components Harness² edits (system prompt, guardrails, tool
guidance, scripts). An open question I'd love to see answered: would Harness²'s Propose–Probe–Compose discover these
edits from execution evidence alone?

**Generating the pack:** `python scripts/export_harness2.py` in
[the project repository](https://github.com/OmPrajapati2110/RTL_Debug_Agent) writes the tasks to `harness2_export/` and
the hidden checks to `harness2_grader/`. Then:

```bash
harness2 --bench local --tasks-dir harness2_export --k 1 --mode parallel
RTL_DEBUG_GRADER=$PWD/harness2_grader harness2-judge --bench local --tasks-dir harness2_export --k 1 --modes parallel
```

Every exported check fails the buggy design and passes the golden fix when run as #160's judge runs it
(`tests/test_harness2_export.py`). I can open a PR with the pack or a dedicated adapter, whichever fits the
maintainers' plans for #160.
