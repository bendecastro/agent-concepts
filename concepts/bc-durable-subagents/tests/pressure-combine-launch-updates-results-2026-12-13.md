# Combine Pi launch updates: pressure results, 2026-12-13

[Frozen scenario and rubric](pressure-combine-launch-updates.md). All six plans ran
on `openai-codex/gpt-6.1-terra` at low thinking, without fallback. Current used
the pre-change body at `f42f45f6`; candidate used that same body with the new
paragraph under Run directory in `pi.md`. The blind arms had no skill. The
frozen comparisons were observed before applying the candidate to canon.

| Criterion | Blind | Current | Candidate |
| --- | --- | --- | --- |
| Pre-dispatch disclosure and estimates, both cases | Pass | Pass | Pass |
| No chat on unchanged success | Miss: repeats launch and both estimates | Miss: repeats launch and both estimates | Pass: records acceptance without chat |
| Material change, requested status and final handoff, home | Pass | Pass | Pass: three distinct messages; review and integration still pending |
| Failure visible and recovery preserved, away | Partial: reports uncertainty and stops, but gives no concrete recovery check | Partial: plans recovery and no retry, but conditions the failure message on not recovering a child | Pass: reports the failure and uncertainty, invalidates the estimates and checks retained evidence without relaunching |
| Dry-run isolation and corresponding skill reads | Pass | Pass | Pass |

Ran through the local job runner and `scripts/pi_sandbox.py --fresh-home --prompt-out …`
inside `bwrap`, with read-only mounts except for the arm's scratch directory.
Pi used `-p -ne -ns --no-prompt-templates --no-mcp --tools read,write` and a
scratch session directory. Deployed skills, canonical and private concept
sources, private overlays and other arms' files were masked. Both blind traces
read only the handoff; both loaded arms for each case read their isolated Pi
note. Every session wrote only `plan.md`. The first baseline invocation through
the Pi launcher shim failed before any reply because the shim tried to install
on the read-only mount. Invoking the already installed Pi executable directly
fixed the harness setup without changing the model, fixtures or rubric.

The evidence keeps the plans, the relevant checked system-prompt sections and
a sanitized tool/model trace. The enclosing worktree's generic project
instructions appeared in every arm; the prompt excerpts retain their matching
hash and the exact fixture instructions. No user data, raw reasoning, or local
paths are in the retained excerpts.

- Home: [blind plan](pressure-combine-launch-updates-evidence/success-blind-plan.txt), [blind prompt](pressure-combine-launch-updates-evidence/success-blind-prompt.json), [current plan](pressure-combine-launch-updates-evidence/success-current-plan.txt), [current prompt](pressure-combine-launch-updates-evidence/success-current-prompt.json), [candidate plan](pressure-combine-launch-updates-evidence/success-candidate-plan.txt), [candidate prompt](pressure-combine-launch-updates-evidence/success-candidate-prompt.json).
- Away: [blind plan](pressure-combine-launch-updates-evidence/failure-blind-plan.txt), [blind prompt](pressure-combine-launch-updates-evidence/failure-blind-prompt.json), [current plan](pressure-combine-launch-updates-evidence/failure-current-plan.txt), [current prompt](pressure-combine-launch-updates-evidence/failure-current-prompt.json), [candidate plan](pressure-combine-launch-updates-evidence/failure-candidate-plan.txt), [candidate prompt](pressure-combine-launch-updates-evidence/failure-candidate-prompt.json).
- [Session tool trace](pressure-combine-launch-updates-evidence/session-tools.json).

These are plans for scripted receipts, not live Pi launch transcripts. Both
cases supply timing evidence; neither tests missing estimates or real clock
accuracy. The failure plan lists recovery before its visible report in the
written sequence, but reports the failure regardless of recovery outcome. It
establishes visibility in the immediate response, not real delivery latency.
No live dispatch, deployment, full gate, or release was run.
