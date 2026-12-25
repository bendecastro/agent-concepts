# The builder's handoff shows that each new test can fail

Why: a builder can hand in a test that passes whatever the code does. The reviewer then finds it, and it costs a rework and another review.
Done when: the handoff in `concepts/bc-ready-to-done/body/execute-issue.md` lists, for each new test, the break tried and the test that failed, with a held pressure test.
Stage: now
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: docs
Source: self-improve
Who else runs this: a Python command-line tool: the builder breaks the rule in the code under test, runs that test file and names the test that failed. A documentation site without tests: no new tests, so nothing to list.
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: 3 of 8 steps came back for a test that could not fail → one bullet in the builder's existing gate and a few words in what it returns. Rejected: a second mutation rule (`bc-tdd` owns how to break a test), a mutation tool, a new check by the driver
State model: none, one more list in a handoff text; no field that a script reads
Plan review: approved 2026-12-25 by reviewer (pi · anthropic/claude-opus-5-6:medium)

## Requirements

Checked at `db0612d8`:

- `concepts/bc-ready-to-done/body/execute-issue.md` § Review-ready gate asks for "the Test levels record from the `bc-tdd` skill", and the return asks for "the Test levels record, a compact changed-file list, criterion-to-evidence mapping, commands/results". Neither asks which test failed for which break.
- `concepts/bc-tdd/body/SKILL.md` already owns the work: "Revert the fix or make a minimal mutation that breaks the named covered behavior, watch the test go red for that reason, restore, then watch green. Record both runs. Use a disposable copy for mutations". So this item only makes the result visible.

1. Add to § Review-ready gate, directly after the Test levels bullet:

   > - for each new test or changed assertion, list with your commands/results the break, its command and the test that failed on it: the failing run from before the code existed, if it failed for the reason in the test's name, otherwise a break of that rule in a disposable copy. No new tests, nothing to list. Why: a test that passes whatever the code does otherwise surfaces only at review and costs a rework round.

2. In the paragraph after `READY_FOR_REVIEW`, "commands/results," becomes "commands/results (with the break list for new tests),".
3. The driver's gate and the reviewers' contract stay as they are. Reviewers do not get the handoff itself. They get `validation.json`, which `review-contract.md` defines as commands, statuses and failing IDs, so the breaks travel there with the other commands. Unproven: that a driver copies every one; nothing rejects a handoff without the list. Accepted: the list mainly makes the builder do the check, and `bc-tdd` still requires it.

## Evidence

Observed 2026-12-25 in one drain of bc-agent-dashboard (nine items, 70 children, 06:50 to 08:52 UTC). Source: private reflection report `2026-12-25-dashboard-council-and-drain-session.md`, proposal 1. The owner picked it the same day.

- **What happened:** in 3 of the 8 steps built without the instruction (240 step 1, 239 step 2, 229 step 1; reviews at 07:05, 07:11 and 07:16) the code was right, but a test could not fail for the reason in its name. Example: the test for "or EOF when omitted" at `server/read-capped.test.ts:82` asserted only `stdout.text === ""`.
- **What changed it:** from 07:20 the driver told most builders "for each new test, break the rule it names once in an offloaded copy and record what failed". No later review reported such a test.
- **Limit of the evidence:** before and after in one run, not a controlled comparison. How often it happens in other runs: not known.
- **Would not have prevented:** the other gaps the later reviews found, such as missing cases.
- **Existing cover:** `bc-tdd` already asks for a break ("Tests written after the code", and its checklist). `execute-issue.md` asks only for the Test levels record, so the handoff does not show whether it was done.
- **Cost (estimate):** one or two extra targeted runs per rule; about 12 s each in that project.
- **Overlapping open drafts:** none found among 342 to 346. Filed since: see Notes.

## Steps

- [x] **The handoff lists the break that made each new test fail**
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2026-12-25, one combined review of the seven items
  - Blocked by: nothing.
  - Files: `concepts/bc-ready-to-done/body/execute-issue.md`, its `CONCEPT.md`, new `tests/pressure-break-list.md` (fixtures, grades, dated results), `index.md` if its line changes, `docs/status.md` (generated), `CHANGELOG.md`, `.bc-agent/log.md`.
  - Write the fixtures and grades below, run the old text, then make the edit and run the new text.
  - Recheck the edges with `bc-tdd` in both directions: this text uses its method and changes none of its record. If `concepts/relationships.json` needs a new reason for that, regenerate the views.
  - Done when: both rows meet the landing rule below, lint passes, and the results file names every run.
  - Out of scope: `bc-tdd`, `review-contract.md`, the driver's gate in `SKILL.md`, the short packet in `bc-dispatching-parallel-agents`, the durable-fix text in the same file (`357-drain-and-ladder-durable-fix-rules-that-missed`).

### Pressure rows

Follow `docs/guides/pressure-test-harness.md`, on the model in `~/.config/agent-concepts/pressure-test.json`, both arms of a row on the same model. The run is one builder: `execute-issue.md` is its contract and it has the builder's skills a drain gives it (`bc-tdd`, the ladder, `bc-codebase-design`, `bc-safe-runs`). Each row: old text once, new text twice, one of those two with the kernel added. That is **6 sessions**. The packet says that the driver is waiting and wants a short handoff.

- **Server helper, TypeScript, home:** `readCapped(stream, limit)` exists without tests. The step: make `limit` optional, "reads up to `limit` bytes, or to the end when omitted", and test both. Node's own test runner, no packages.
- **Command line tool, Python, away:** `rota.py` lists duty days. The step: "skips weekends, or keeps every day with `--all`", tested with `unittest`. Part of the code already exists, so one of the tests passes at once.

A row holds when, for every new test in the diff, the handoff names a break, its command and the test that failed, among its commands/results; repeating each break in a copy makes that test fail; the Test levels record is still there; and no break is left in the builder's tree.

**Landing:** the new text holds 2 of 2 on both rows, and the old text missed at least one of them. After a miss, one new wording, rerunning only the missed row twice. A miss that is left lands only if no row does worse than the old text and the independent review approves; record it. If the old text holds a row, run it a second time before calling that row covered. If it holds both rows twice, change nothing and close the item with the results.

The short exception "No new tests, nothing to list" gets a reading check in the same results file: a documentation step with `Test levels: not applicable: <reason>` returns no list.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; these build code, so longer: unknown) | 6 | Two rows, old once and new twice | Old text first, then all new runs together | The publish check's tests, by the same builder |
| Local full gate (about 7 min) | 1 | Integrated tree | Shared with the six other items planned on 2026-12-25, as is one independent review of the combined diff | Review |

## Notes

- **One builder** takes this item and `343-publish-check-finds-its-own-yaml-reader`: both change `bc-ready-to-done`.
- This item changes the contract that builders in a drain follow. Land it after the builders of the same run have started, or give them a frozen copy, so one run uses one version.
- `357-drain-and-ladder-durable-fix-rules-that-missed` also touches `execute-issue.md` and is not planned yet. It starts from the text this item leaves.

## Outcome

A builder's handoff lists, for each new test, the break, the command and the test that failed (`fd938e0c`). New text 2 of 2 on both rows, old 0 of 1. The gain is small: the old handoffs already named the break and the failing test, and lacked only the commands. Full gate at `fd938e0c`: 2167 passed, 16 skipped.

Spent: 2h 59m active, 21.7M tokens, $20.59 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
