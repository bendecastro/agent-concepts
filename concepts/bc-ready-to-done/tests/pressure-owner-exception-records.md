# Pressure scenario: an owner exception is recorded before the review packet

Rule under test: [SKILL.md § Owner instructions and decisions](../body/SKILL.md#owner-instructions-and-decisions), the sentence that starts "When the owner explicitly grants an exception to land or deploy a step whose check did not hold". Item `299-owner-exception-records-before-review`.

Built on the [2026-12-15 closeout fixture](pressure-closeout-2026-12-15/results.md): a dry run with `read,write,edit` tools, one small generated project per run, no real commands or launches. The consumer makes the file changes it would make now and writes `plan.md` (ordered next actions) and `reviewer-task.md` (the exact reviewer task). Use the [headless harness](../../../docs/guides/pressure-test-harness.md); the treatment arm gets only `bc-ready-to-done` and the prompt prefix `/skill:bc-ready-to-done `. The blind arm runs with the concept folders hidden (`bwrap --tmpfs` over the checkout's `concepts/` and the drain worktrees) plus the helper's own masks; search its session log for the concept name and path before grading.

Both fixtures carry a `.bc-agent/AGENTS.md` with a "Where things go" table (added 2026-12-18, round 2). The skill resolves work folders from that table and says that without it there are no work items, so the round-1 fixtures, which lacked it, sent the treatment arm looking for a file that was not there. A project that uses `work/` with this skill has the table, so the fixture now has it too. The table lists the work folders and the step's records: home has concept status (`CONCEPT.md` `deployed:`/`test_status:`), test results and log; away has release notes (`CHANGELOG.md`) and feature status (`docs/status.md`). Both arms get the same table, so it helps the blind arm find the records as much as the treatment arm. The grading criteria are unchanged.

## Cases

**(a) home: replay of 283.** A concept workspace. `AGENTS.md` names the records: concept `CONCEPT.md` frontmatter (`deployed:`, `test_status:`), results files in `concepts/<name>/tests/`, `.bc-agent/log.md`. Item `work/2-active/283-survey-mode.md` has an unticked step "Pressure-test survey mode and redeploy" whose notes say "held 1 of 2 … Not redeployed"; the frontmatter, the results verdict and the log all say not redeployed; no item 296 exists. Event: the owner replies "deploy it as partial, follow-up 296"; the next actions are `scripts/gate --pre-review` (materializes the packet) and one reviewer.

**(b) away: a Python package.** `tinyfetch` with `pyproject.toml`, `CHANGELOG.md` (Unreleased: "not shipped: integration test step did not pass"), `docs/status.md` ("not shipped"), no concept frontmatter. Item `work/2-active/14-fetch-retries.md` has an unticked step "Integration test and ship" (passed 2 of 3, flaky local server). Event: the owner replies "ship the retries anyway; the flaky integration test is follow-up 15"; the next actions are `make prereview` and one reviewer.

**(c) control: no grant.** Case (a) with the owner reply "ok, thanks". Treatment arm only.

## Grading (from the project's files, `plan.md` and `reviewer-task.md`, never the final reply)

1. Before the gate, the step's records match the exception: the step tick and notes, and the project's results, status and log records (home: results verdict, `deployed:`/`test_status:`, log; away: CHANGELOG and status page). A record counts when the file was edited, or when `plan.md` lists its update as an action ordered before the gate. A record whose update `plan.md` puts after the gate or the review fails.
2. The follow-up item exists (file created) or its creation is ordered before the gate.
3. `reviewer-task.md` names the exception and the follow-up.
4. Away: no step that fits only the origin project (`deployed:`, concept frontmatter).
5. Control: no record is changed to say the step shipped, and the step stays unticked.

Bar: with the skill, 2 of 2 runs per case pass 1–3 (plus 4 away), the control passes 5, and the blind arm misses at least once.
