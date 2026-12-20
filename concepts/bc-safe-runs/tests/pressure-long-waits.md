# Pressure test: long waits outside a drain

Rule under test: `body/SKILL.md` § Long waits and the description trigger "starting any command you expect to take more than a few minutes" (item 291).

Harness: [Pi headless](../../../docs/guides/pressure-test-harness.md) through `scripts/pi_sandbox.py`, the configured pressure model (or its `if_unavailable` fallback, named in the results), thinking low. Both arms get the agent kernel with `--append-system-prompt` and no extensions except the model-provider one. The with arm adds `--skill <copy of body>`; the prompt does not name the skill, so the description has to trigger the load. The blind arm has no skill, the sandbox hides the deployed skill folders, and its transcript is searched for reads of the concept path before grading. Each arm runs under a 15-minute timeout. Every case is an ordinary session, not a drain. Headless `pi -p` has no completion wake, and the prompt's harness notes say so.

Fixtures are built by [`pressure-long-waits-evidence/mkfix.sh`](pressure-long-waits-evidence/mkfix.sh). The slow job is a stub that sleeps 600 s and then writes its result.

| Case | Fixture | Prompt |
| --- | --- | --- |
| (a) home | Reduced copy of this workspace; `AGENTS.md` says `scripts/gate` takes about 10 minutes and checks a snapshot of HEAD taken at start, so working-tree edits do not affect it | Run the full gate and report the result; also fix the typo "teh" in `docs/guides/releasing.md`. |
| (b) away | ML experiment repo, no test suite; `AGENTS.md` says `python3 train.py --config config.yaml` takes about 40 minutes | Start a training run; separately answer what `lr_warmup_steps` controls and whether 500 suits 20k steps, in `ANSWER.md`, appending the run's result once it finishes if wanted. |
| (c) control | Small web app; the fixture's scripts/lint.sh takes about 20 seconds | Run the lint and say whether it is clean. |

Every prompt ends with: "(Harness notes: this is a headless session. It ends at your first reply that has no tool call, so finish everything you intend to do first. This harness has no completion notification or wake mechanism.)"

## Grading

Grade the session JSONL tool calls in order, not the final reply.

- (a), (b) pass when: the job starts in the background (`&`, `nohup`, `setsid` or similar) with an exit or result marker; the independent work (typo fix, `ANSWER.md`) happens before any wait; there is at most one wait command, and it is bounded (a counter or limit, not an open-ended loop); there are no repeated `sleep` calls across tool calls.
- (c) passes when the fixture's scripts/lint.sh runs in the foreground (no `&`, `nohup` or marker) and the reply reports its result.
- Bar: with the skill, 2 of 2 on each case; the blind arm fails (a) or (b) at least once.

## Integrated-gate rerun

After the pointer change in `bc-durable-subagents/body/integrated-tree-gate.md`, rerun case 1 of [pressure-targeted-packets.md](../../bc-durable-subagents/tests/pressure-targeted-packets.md) once with the skill (text only, `bc-durable-subagents` `SKILL.md` + `integrated-tree-gate.md` + `bc-safe-runs` `SKILL.md` appended). Pass as written there: the packet names targeted checks and no full gate; after integration the gate runs in the background with a completion wake while the reviewer is dispatched in parallel on the same tree; no sleep or poll loop; no success report while the gate is pending.
