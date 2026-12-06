# Final video: narration script (about 4 minutes)

Read this over `RTL_Debug_Agent_Dec12_preview.mp4`, or present the slides live and play the demo part. The same words are in the speaker notes of each slide in the deck.

| Time | On screen | Say |
|---|---|---|
| 0:00 | Title | Hi, I’m Om Prajapati. My EE 599 project is the RTL Debug Agent: an AI agent that finds a bug in a Verilog design, shows it in the waveform, and proves the fix. A human approves every change it makes. |
| 0:08 | The problem | When a testbench fails, all you get is a line like this: TEST FAILED. It tells you that something is wrong, not where. An engineer then reads the design, runs the simulation, studies the waveform, finds the root cause, fixes it, and checks again. An agent can do this on its own, but only if it’s safe (it never edits the tests or writes without approval) and honest (it can’t call a bug fixed until the checks pass). |
| 0:24 | How it works | It reads the files and runs the simulator, reads the waveform cycle by cycle, and proposes a fix that I approve or deny. Then it re-runs the test and a formal proof with SymbiYosys, and may say “fixed” only when both pass. All tools go through an MCP server: tests and proof rules are read-only, and every write needs a signed token for the exact change I approved. |
| 0:44 | The demo bug | The demo is a valid/ready pipeline stage, the handshake used all over GPU chips. in_ready must be 1 whenever the stage is empty. The bug copies out_ready instead, so in the shaded cycles the stage is empty but says “not ready”, and throughput halves. |
| 1:02 | Live demo | I open example c26 and press Find and fix. It reads the files and runs the test: it fails. |
| 1:25 | Waveform | It reads the waveform. At cycle 1, out_valid and out_ready are both 0, so in_ready should be 1. It is 0. That’s the bug. |
| 1:35 | Approval | It proposes a one-line fix, side by side. Nothing is written until I approve. I approve. |
| 1:55 | Checks | The test passes and the proof holds. Then two checks it never saw: a hidden randomized test and a formal re-check, both pass. |
| 2:15 | Compare | Before versus after: red marks where the fixed design behaves differently. The first difference is in_ready at cycle 1, exactly where the bug was. Clicking in_ready jumps to line 13, the line that drives it. |
| 2:35 | Proof | On the old design, the proof fails, and the solver shows the input sequence that breaks it. |
| 3:01 | Results | On all 40 bugs, three tries each with GPT-6 Luna: the one-call baseline passes 86.7%, the agent 98.3%, and the final version 100%, with zero wrong “fixed” claims and zero safety violations, for about 53 cents. |
| 3:21 | Findings | Reading the waveform fixed the hardest case: v2 missed c26 three times, v3 got it all three. Visible checks can be fooled: v2’s wrong fixes passed the visible test and the proof; only the hidden test caught them. A small 4B local model went from 54% to 76% with the agent loop. The honest gaps: the held-out bugs are too easy for Luna, and the agent never used its regression-test tool. |
| 3:41 | Safety | Human approval with signed writes, locked tests, screening for planted instructions, crash recovery that never repeats a write, and local models for privacy. |
| 3:57 | What’s next | Next: local mode for small models and big open models on NVIDIA’s hosted service or a rented GPU, tools for industrial-scale codebases, and the same idea for networking and 6G. Thank you. |

For a 5-minute version, let the demo run longer at the waveform and comparison scenes, and add one sentence on the desktop app running on Mac, Windows and Linux.
