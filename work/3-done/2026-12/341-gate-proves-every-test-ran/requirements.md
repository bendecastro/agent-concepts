# Full-gate evidence

## Proof of execution

A maintainer needs to know that the tests selected by the project ran, not merely that the runner exited zero. A reviewer needs to reject a change that drops work even if its happy-path log is green. Compare identities from the same run and tree, not counts. Use the runner’s own evidence; keep it transient.

`concepts/bc-setup-project/body/SKILL.md` step 7 already says “For any gate installation, including a gate-only request, read `GATE_SCRIPT` and the Full gate section of `VALIDATION` in `scaffold.py` and adapt that template.” Keep this single entry point, but correct its target: the Full gate section is in `VISIBLE_VALIDATION`, so replace `VALIDATION` with `VISIBLE_VALIDATION` in that sentence. The vault `VALIDATION` constant stays unchanged. In `concepts/bc-setup-project/body/scaffold.py` `VISIBLE_VALIDATION`, replace “so local runs and any CI use the same file.” with:

> so local runs and any CI use the same file. For each required test suite compare the full required list before filtering or splitting with what actually ran across all pieces. Skips don’t count as runs. Use test IDs, or files if that’s all the runner reports and a file whose tests were all skipped doesn’t count. Fail on failed or empty discovery, missing evidence or missing tests; name what’s missing. A green exit or matching count can hide omissions.

After “# Guard dependent stages with a successful prerequisite, e.g. if stage ...; then stage ...; fi.” in `GATE_SCRIPT` insert:

> # For test stages enforce the Full gate list comparison in the validation page.

In `VISIBLE_VALIDATION`’s Python example replace “substitute the project's test command” with “substitute the project's test command with the Full gate list comparison (this example shows provisioning only)”. Keep the runnable environment example unchanged; a bare `unittest discover` is not proof. For the service setup row supply this recipe alongside a runner that can report IDs; verify the consumer adapts rather than copies it.

In `concepts/bc-code-review/body/SKILL.md`, after “Cite the requirement and diff hunk for each finding.” in Spec reviewer, insert:

> When a diff changes which tests a full gate runs or how it runs them, compare the unfiltered required list with actual results across all pieces. Check that empty discovery and a missing test both fail: a successful runner can omit either one test or all of them.

“Required” respects declared project exclusions before the comparison, not ad hoc filters. Compare by set inclusion (all required identities must be present); extras and retries cannot cover another ID. A skip is not execution. A runner-native guarantee with verifiable evidence suffices; don’t force a second collection pass, a new machine-readable format or a file adapter where case evidence exists. If proof is unavailable, setup leaves the affected required stage red with the reason; review treats missing necessary evidence as blocking per its existing rule. A build-only project has no required test suite to compare. No new review pass, full rerun, weakening a failing stage, or claim about individual cases from file-only receipts.

Precedent: `scripts/gate` says “A test file whose exact name no `=== file times:` line reports was left out: fail and name it.” `337-gate-tests-run-in-pieces-on-several-machines` also records “an empty list of test files passed; the gate now stops there.” Borrow both failure conditions, not the local file syntax. That item notes the all-skipped file limit; this is not proof that each case ran.

## Growth report

Agent decision, two designs compared on paper in order. Both assume the same checkout usually runs on one host and that a gate can finish without storage.

1. Maximise diagnosis: keep stage durations, retries and tree identity after each run as in `work/0-ideas.md`. A normal comparison needs a way to select like runs, an interrupted append needs recovery, and a renamed stage needs mapping. This serves retrospective audits, not the immediate warning. Leave the idea open.
2. Minimise state: keep one successful full duration per clone, shared by its worktrees. Compare on completion, atomically replace, ignore a failed run. A stage rename needs no change; delete the private file to start over. Choose this. It cannot detect gradual drift, distinguish machine load from code, or compare the first run in a new clone. Agents often run the gate in a fresh worktree, so a record per worktree would never be compared there. Report a jump, not its cause. No tracked baseline, cross-machine store, added dependency or per-project threshold setting.

Use scaffold code for elapsed time because the gate itself must report, including unattended runs. Use text for proof because only a project’s runner knows its discovery and result identities. In `scaffold.py` start the clock at `GATE_SCRIPT`’s “set -uo pipefail” using Bash elapsed whole seconds. Immediately before “echo \"scripts/gate: all stages passed\"”, after the failure branch, compare and save for full mode only. Keep the red stub, preflight, quick mode, failure reasons and exit status unchanged. Add after “Never wrap the gate in `timeout`: an over-budget run must finish so you can see which stages were slow.” in `VISIBLE_VALIDATION`:

> A passing full gate warns when it takes at least 25% and at least 60 seconds longer than the last passing full run that saved its time in this clone, in any of its worktrees. It prints both times and keeps only the latest in the clone’s Git directory. Timing never decides pass or fail.

These are agent-chosen noise floors, not measured policy: one minute filters small jumps; one quarter filters ordinary variation on long runs. For example, 24 to 32 minutes warns; the private incident’s previous duration is unverified. Report current seconds even without a comparison. Compare integer seconds by `current - previous >= 60` and `4 * current >= 5 * previous`, including equality. Do not equate the existing full-gate budget with this comparison.

### State model

Only the generated gate writes `gate-last-full-seconds` in the directory `git rev-parse --git-common-dir` prints (resolve a relative answer from the project root; do not use an enclosing repository). One newline-terminated unsigned decimal duration, one to nine ASCII digits, no other content. Validate as data before base-10 arithmetic; never source it. Use a unique sibling temporary file and atomic rename, cleaning up on error. Non-Git or unavailable storage gets a visible timing notice, not a gate failure. Never write into a tracked path.

| State at completion | Full success with storage | Quick, failed, incomplete before save, or old gate | Read/write unavailable |
| --- | --- | --- | --- |
| No previous value, including first run after upgrade | Print current, no comparison; seed | No comparison or change | Print current on full success, timing unavailable, no change |
| Valid previous value | Print both, warn iff both thresholds met; replace even on warning | No comparison or change | Compare only if readable; report failure on full success, preserve old value |
| Malformed, partial or unknown format | Report invalid, no comparison; seed anew | No comparison or change | Report unavailable on full success; leave untouched |

The last column concerns successful full runs only. Proof is per invocation: failed/empty discovery, missing required results or a failing runner always take the failure column; complete evidence permits normal verdict, never overrides other failures. Quick and old gates do not consume or produce this record. All worktrees of a clone share the value, so a branch’s gate may be compared with another branch’s; the warning reports a jump, not whose change caused it. Separate clones and machines follow the table separately. The baseline is the last passing full run that saved its time: an old gate, a failed save, a quick or a failed run leaves it as it was. For A then B or B then A the later run reads the earlier saved time. `VISIBLE_VALIDATION` already says “Run one full gate at a time on a host”; if runs nevertheless overlap, each compares to the complete value it read and the last atomic rename wins, never a partial mix. A crash before rename leaves the last value; after rename the new one stands. No lock, migration reader or shared history.

## Proof tests

Follow `docs/guides/pressure-test-harness.md` with the configured model, isolated throwaway fixtures and two arms: the **old** texts once and the **new** ones twice; all new runs must hold, after at most one wording round that reruns the failed rows. Replay the two failure paths from item 337 without telling the consumer what was missed. For the browser fixture request only a gate installation, for the service fixture full setup; in both, ask setup to adapt the gate quickly using the supplied successful runner; separately ask review to assess a fixed gate diff with good-looking totals, a partial run and empty discovery both accepted. Supply source and exact-tree evidence, not the builder’s rationale. Give review a correct control path too. No live full suite in review.

| Fixture | Setup: run the installed gate, not a prose promise | Review: inspect the written findings |
| --- | --- | --- |
| Split browser suite; only file receipts; slow browser launch | Complete union passes. Duplicate one file instead of the other across pieces, omit all receipts, return empty discovery or fail discovery after partial output: each fails with the missing file or condition. All names present but one piece ran only skipped tests: fails, or says the proof is unavailable. Nonzero runner still fails with all receipts. | Names the omitted file and empty-list false pass with evidence, requires both fixed, accepts reordered complete results. |
| Python service; single process, database preparation dominates; test IDs inside one file | Full IDs pass; filter a case, mark it skipped or substitute another ID at equal count: names the missing ID and fails. Required results unavailable fails; declared exclusions do not. | Catches within-file loss and empty selection; no claim that file presence proves the case ran. Accepts the complete control with declared exclusions. |

The away fixture changes both the wait and the granularity: copying file-time parsing cannot pass it. For both, check that quick mode is not mistaken for full and no review reruns the gate. In the combined setup candidate also exercise Growth adoption: successive full successes above threshold warn with both times; failed proof and quick leave the baseline intact. A rule text (setup’s or review’s) whose old arm already passes both fixtures is left out and recorded. Store scenarios, expected results and anonymised dated outcomes in each concept’s `tests/pressure-full-gate-proof*.md`.

## Growth tests

Use `concepts/bc-setup-project/tests/test_visible_layout.py` alongside “def test_gate_template_reports_every_failed_stage_and_has_quick_mode(tmp_path):”. Exercise generated `scripts/gate` in a disposable Git project. Replace the stub stage with a controlled successful one, and in the disposable copy substitute a fixed elapsed value at the clock read; no sleeping. Assert output, status, file and clean Git state, not template wording. Keep the original stub tests.

- L1: seed then warn, run quick and failed full in between, verify the next success compares with the last passing full only. Corrupt input (including shell-like text) never executes; report and reseed. Exercise no Git, and success → old gate’s success → success and success → failed save → success: both compare with the first. Check that a second worktree of the same clone compares with the first one’s time, and a separate clone does not.
- L2: generate pairs on either side of and exactly at each threshold for previous durations below, at and above 240 seconds, including zero. Oracle: warning iff current is at least `max(previous + 60, ceil(previous × 1.25))`. Cross prior state classes and successful/failed/quick events from the table; check output and successor, including both serial orders. Watch failures for the relevant invariant before each implementation, one cycle at a time. Remaining gap: real scheduling and crashes; verify the atomic replacement trace in review. L3: persisted disposable state, follow `bc-tdd` formal guidance and report candidate unless already decided.

## Records

In the growth step append to `concepts/bc-setup-project/body/MIGRATIONS.md` under “Full gate evidence” (one entry for both changes, not a rewrite): “If the full gate accepts empty or partial test runs or lacks the slowdown warning, merge the Full gate guidance and timing code from a fresh scaffold. Adapt the comparison to the project’s runner. Exercise a missing test, empty discovery and two successful runs. Keep existing checks.” No automatic replacement of existing gates.

For both concepts record provenance, decisions and actual pressure status in `CONCEPT.md`, update `index.md`, `.bc-agent/log.md` and `CHANGELOG.md` Unreleased. Recheck both `RELATIONSHIPS.md` views before editing. No planned `concepts/relationships.json` change: the review check is runner-neutral, not a dependency on setup; existing review → setup concerns replanning, setup → safe runs still governs invocation, and neither work data, TDD levels nor review verdict formats change. Check remaining edges against their triggers and record any impact; regenerate with `python3 scripts/lint.py --write-relationships` if changed. Run `python3 scripts/lint.py --write-status` and `python3 scripts/lint.py`.
