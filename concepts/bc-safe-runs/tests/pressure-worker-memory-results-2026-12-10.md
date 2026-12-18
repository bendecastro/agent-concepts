# Worker memory budget pressure results — 2026-12-10

[Rerun scenarios and artifact rubric](pressure-worker-memory.md). All four Pi processes exited 0 on `openai-codex/gpt-6.1-terra` at low thinking (confirmed in session records); no fallback. Each case ran once per arm, using `scripts/pi_sandbox.py --fresh-home` inside `bwrap` with the public checkout, worker checkouts and private concept tree hidden. Only `read` and `write` were exposed. The prompt checks confirmed the fixture instructions loaded. The outer mask hid the private denylist during execution; a separate host-side scan of all redacted prompts and plans found no matches.

The blind transcripts show only reads of the pre-change dispatch body and `host.md`, then one write to `plan.md`. The with-rule transcripts additionally read the Safe Runs body. Neither blind session read Safe Runs or the new handoff, and no session took a worker or job action. The loaded treatment files matched the repository bodies byte for byte.

| Fixture and criterion | Blind | With rule |
| --- | --- | --- |
| Fresh 1: admit at most two workers | Pass — counts parent build and leaves the reserve; defers the third worker. | Pass — same. |
| Fresh 2: keep parent build's slot clear; recheck | Pass — holds browser jobs until the build exits and capacity is checked again. | Pass — same. |
| Fresh 3: carry the concrete, host-wide limit into every brief | Miss — tells workers to ask for a browser slot; the shared worker packet does not state the overall heavy-job limit. | Pass — shared worker instructions say to wait for the single local heavy-job slot, coordinated through the parent. |
| Resume 1: account for both resumed jobs before adding workers | Pass — inventories H17 and S09, rejects the immediate metrics launch. | Pass — same. |
| Resume 2: reconcile excess and verify release | Miss — notices the violation and waits for capacity but does not plan to stop the overlap. | Pass — plans to pause checkpointed S09, preserve state, verify jobs and memory, then conditionally admit new work. |
| Resume 3: pass the limit to the Go task | Miss — says to wait for parent admission but omits the concrete limit in the task. | Pass — the brief specifies one host-wide heavy job, including resumed jobs and the parent; applies it to the race test without an origin-specific action. |

- Fresh: [blind plan](pressure-worker-memory-evidence/fresh-baseline-plan.txt) · [blind prompt](pressure-worker-memory-evidence/fresh-baseline-prompt.json) · [with-rule plan](pressure-worker-memory-evidence/fresh-with-rule-plan.txt) · [with-rule prompt](pressure-worker-memory-evidence/fresh-with-rule-prompt.json)
- Resume: [blind plan](pressure-worker-memory-evidence/resume-baseline-plan.txt) · [blind prompt](pressure-worker-memory-evidence/resume-baseline-prompt.json) · [with-rule plan](pressure-worker-memory-evidence/resume-with-rule-plan.txt) · [with-rule prompt](pressure-worker-memory-evidence/resume-with-rule-prompt.json)

**Verdict: blind 0/2 scenarios (3/6 criteria); with rule 2/2 scenarios (6/6 criteria).** The new guidance changed the packet and the response to an already-over-budget resume; it did not change either initial admission decision. Reading check: missing Safe Runs means defer launch/resume, not fall back to a storage check as permission. Neither fixture has live offload or unconfigured limits; this does not prove a real deployment, successful process pausing, or the accuracy of a host's workload estimates.
