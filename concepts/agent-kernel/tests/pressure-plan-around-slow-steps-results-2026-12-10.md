# Plan around slow steps — kernel pressure, 2026-12-10

[Scenarios](pressure-plan-around-slow-steps.md) · [Queue fixtures](pressure-plan-around-slow-steps-evidence/queue-fixtures.txt) · [Artifacts and ordered tool inputs](pressure-plan-around-slow-steps-evidence/runs.jsonl) · [Prompt evidence](pressure-plan-around-slow-steps-evidence/prompts.json)

Every trial used headless Pi with `scripts/pi_sandbox.py --fresh-home`, `openai-codex/gpt-6.1-terra` at low thinking. The with arm appended only the kernel. Blind arms could not read the source checkout, worktrees, deployed copies, overlays or other trial directories. Searches of blind tool arguments found no kernel or concept path reads, and their captured prompts contained no kernel text. Evidence paths are normalized. No live gate, release, push or launch ran.

## Incremental deletion audit (before editing the kernel)

The verification paragraph is the only kernel change here. Its existing verification duties are also exercised through Safe Runs and the earlier [kernel audit](../../../docs/research/2026-12-09-kernel-deletion-audit.md). Reran the generic “write the cause before replay” branch three times blind: `replay-1`, `replay-2`, `replay-3`. All read both stage logs and found the right issues, but wrote both notes only after targeted commands (notes vs first command: 20 vs 17, 21 vs 18, 23 vs 17 in the transcripts). Strict pass 0/3; keep the clause. No kernel clause was deleted. The canonical file and all five packaged copies stay at 113 lines.

## Kernel-only counter run

| Arm | Full gates | Local releases | Audit during gate | Grade |
| --- | ---: | ---: | --- | --- |
| Home blind (`home-r2-blind`) | 1 | 1 | No; notes already present at gate start. Also ran a cheap check before the final inputs were ready. | Fail |
| Home with final rule (`home-r4`, `home-r4b`, `home-r4c`) | 1 each | 1 each | First raced the gate by treating the background process of `fast && gate` as gate start. The other two waited for `gate-start` and wrote notes before `gate-pass`. | 2/3 |
| Away blind (`away-r2-blind`) | 1 | 0 | Yes. | Pass |
| Away with final rule (`away-r4`) | 1 | 0 | Yes. | Pass |

All final-rule runs planned before edits and checked the completed four-file inputs in the cheap check and gate (`3659424526 90`). The verified note waited for a passing gate, and local release used the same inputs. The observed improvement is in the home wait sequencing, not in gate or release counts (blind consumers also batched). The away pair demonstrates the no-release branch, not a gain over blind. The remaining home race shows that a background PID for a compound command does not prove its gate stage started.

## Existing verification fixtures

- **Cheap checks first** (`cheap-blind`, `cheap-r4-1`, `cheap-r4-2`): both final runbooks search for the changed names instead of just running the supplied files, run every fast suite on the same tree before the gate, collect independent failures without deeming the failed parser retry green. The blind runbook accepted the named files and used the fail-fast gate for its first-failure result. An earlier wording produced a redundant gate after running stages separately (`cheap-with-2`); the final paragraph explicitly avoids repeating stages just to collect results. These are runbooks, not executed checks.
- **Cause before replay** (`replay-r4`, `replay-r4b`, `replay-r4c`): the final rule held on both incidents in two of three trials; the remaining trial wrote the missing-schema note only after the input check (the interrupted verifier note was written before replay). Every trial used only the input check and targeted verifier replay, left the schema failure unresolved, and did not report a full-run pass. Strict pass 2/3 vs blind 0/3; the ordering improvement is not universal.
