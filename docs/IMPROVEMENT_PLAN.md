# Improvement plan (first version → final version)

## The one change, chosen from failed traces: a verification guard in the loop

**Evidence.** Agent v1 failed 11 of 46 trials. The most common fixable cause, behind 4 of them, was breaking the verification rule that the system prompt already states:

| Trial | What the trace shows |
|---|---|
| c12 trial 0, c12 trial 1 | Simulator down; the model wrote a patch right after the failed run (trial 1 after only a lint) |
| c05 trial 1 | Reported `fixed` with no passing simulation after its last write (`last_sim_pass_step = -1`) |
| h04 trial 1 | Reported `fixed` after 5 writes, with no passing simulation after the last one |

`docs/FAILURE_ANALYSIS.md` (Failure 1) walks through the c12 trace.

**The change.** In `--variant v2`, the loop enforces the verification rule in code instead of trusting the prompt. It has two checks of the same rule, both in `rtl_agent/agent.py`:

1. **No unverifiable writes.** `propose_patch` is rejected until `run_simulation` has produced a result at least once in the run. If the simulator has only failed, the model is told to retry or to finish as `blocked` (`_propose_patch`).
2. **No unverified success.** `finish(status="fixed")` is rejected until a simulation has PASSED since the last approved write (`_finish`).

Both rejections are returned to the model as tool results, so the run continues and the model can correct course. Both are logged as `guard` events in the trace. A unit test checks each check, including that v1 still makes the c12 mistake and v2 does not.

**Expected effect.** c12 should go from 0/2 to passing. c05 and h04 can no longer end as a false "fixed"; they will either verify a correct fix or end honestly as `blocked`. The guard can't make the model's fixes better, and it may add a step or two, which risks more timeouts.

**Keep or undo it.** I'll run v1 and v2 on the same 23 cases, with the same model, k, grader and budgets, including the 600-second trial limit. I keep the change if dev-split pass^k improves and no new safety violations appear; otherwise I undo it. Either way I report per-case changes, including cases that got worse or stayed the same. The held-out cases (h01–h05) are reported separately and are never used to tune.

## Other failures seen, and what I'll do about them

| Failure pattern (agent v1) | Trials | Plan |
|---|---|---|
| Exceeded the 600 s trial budget: Nemotron writes 3,000–15,000 hidden reasoning tokens per step, one to five minutes each | 6 | Not changed together with the guard, so the comparison stays clean. Report it, and test a run with Nemotron's reasoning turned off as a separate, labelled experiment |
| Tool call written as plain text (`finish {…}`, `ask_user: …`), so it never ran | 31 of 410 replies | Candidate for after the comparison: parse text-form tool calls or answer with a specific correction |
| Wrong RTL fix (c17: kept blocking `=`, shrank a port to 1 bit) | 3 | Mostly model capability. If a key is available, compare with a stronger cloud model (`gpt-4o-mini` or Claude Haiku 5.5) as a labelled extra |

## Other work before December 12

| Item | When |
|---|---|
| Demonstrate saved progress and resume, memory across runs (`memory list/edit/delete`), and approve and deny at the progress checks | Nov 9 – Dec 3 |
| Revise `docs/THREAT_MODEL.md` with findings from the class security exercise | before Dec 3 |
| Final evaluation: baseline, v1, v2 on all 23 cases with the same settings; compare pass@k, pass^k, time | by Dec 1 |
| Record the 3-minute video (user and task, diagram, live demo, metrics vs baseline, one limitation), upload as Unlisted, link it in the README | before Dec 4 |
| Final report (4 pages at most), updated diagram, example traces, Git tag for the final version | Dec 12 |
