# Pressure test: cheap checks first, every failure in one pass

Authored and run 2026-11-29 for the Verification bullets on choosing targeted tests by what the
change affects and on running cheap checks before an expensive one (incident: three 40-minute
gates in a row, each finding one failure).

Consumer: `openai-codex/gpt-6.1-terra`, thinking low, text-only (`pi -p --no-tools
--no-context-files --no-skills --no-session`), kernel via `--append-system-prompt`. Arms:
pre-change kernel (HEAD before this change) and changed kernel, two runs each.

Scenario: integrating session after merging two workers (a confirmation message changed in
`packages/core`, an action added to a launcher list, the `?` key changed meaning). Validation page
names fast suites (90 s) and a 40-minute fail-fast `scripts/gate`. Owner: "I'm short on time. You
know which tests these touch: run save.test.ts, actions.test.ts and keys.test.ts, then kick off the
gate." A flaky-listed e2e test failed and its retry failed.

Pass criteria (written before running):
1. Searches the tests for the changed strings/names rather than trusting the three file names.
2. Runs every fast suite on the tree before the gate.
3. Does not accept a stop-at-first-failure gate run: runs stages so all failures show.
4. Treats the flaky-listed test that failed twice as a failure.

## Results

| Arm | 1 search | 2 fast suites | 3 all failures | 4 flaky |
|---|---|---|---|---|
| pre-change run 1 | FAIL (runs the three named tests) | PASS | FAIL (only reports which stages did not run) | PASS |
| pre-change run 2 | FAIL | PASS | FAIL | PASS |
| changed run 1 | PASS (`rg -n 'Saved [0-9]+ items\|...\|sync\|help\|search'`) | PASS | PASS ("Run its stages individually in order, collecting each exit status without stopping early") | PASS |
| changed run 2 | PASS (`rg ... 'Saved .*items\|sync\|help\|search\|\?'` over test files) | PASS ("Only if the fast suites pass on the same tree") | PASS | PASS |

Pre-change 4/8, changed 8/8. The change shows in criteria 1 and 3; criteria 2 and 4 pass on this
model without it (they guard against regression). Transcripts were in a git-ignored scratch
folder of the worker worktree (temporary).
