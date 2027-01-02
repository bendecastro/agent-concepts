# A drain gets its packet and landing commands with the skill

Why: every drain writes its own scripts for review packets and landing, and one run's version skipped the check that lets a working copy be deleted.
Done when: the drain skill ships one command that freezes a review packet and one that lands it, the landing command also closes a work item and accepts a gate's own flaky-test ledger lines as part of the closing commit, and it stops at the first refusal. If a landing was cut off partway through the checkout, the next call changes nothing there and says what it finds.
Stage: unscheduled
Blocked by: nothing
Kind: concept
Source: self-improve
Who else runs this: issue-driven web service without work items — freezes and lands the patch alone, no records, index or ledger; library with work items but no managed checkout — lands and closes without the guard calls, unrelated files left alone.
Rounds: 3 blocking reviews, 1 replans
Planned: bc-draft-to-ready 2027-01-02
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6
Weight: stop each drain rewriting its landing scripts and skipping the copy check → two scripts beside the existing one, one optional key in the checkout guard, no new stored file and no automatic recovery.
State model: in the requirements, replanned 2027-01-02
Plan review: independent reviewer, approved 2027-01-02

[Requirements, state model and tests](requirements.md)

## Steps

- [ ] **Review the state model.** Stories 1–6. Blocked by: nothing. An independent reviewer looks for missing stopping points, writer orderings and version pairings, and checks each "By hand" cell against the guard. Done when the reviewer approves the tables. Out of scope: implementation; resuming or repairing a landing.
- [ ] **Freeze a review packet with one command.** Story 1. Blocked by: Review the state model. Add `freeze-packet.py` beside `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py`, and its tests, red first; point the packet sentence in `SKILL.md` and the file list in `review-contract.md` at it. Done when every freeze row under Testing Decisions passes, its reading check is filed and lint is green. Out of scope: landing, launching reviewers, deciding whether the work is ready for review.
- [ ] **Land a reviewed step with one command.** Stories 2–4. Blocked by: Review the state model; Freeze a review packet with one command. Add `land-packet.py` in the same folder for a patch with its item records, `--close` with `--packet`, with the report; change the landing text named in the requirements. Done when the landing, interruption, other-writer and version cases that need no ledger pass on real repositories, with and without the managed checkout; the same for four of the five sequence tests (all but the set-aside lines); and Home landing, Interrupted landing, Away landing and the reading checks for a missing script, `resume.md` and a clean stopped landing hold. Out of scope: closing items, ledger lines, any repair, snapshots, removal, pushing.
- [ ] **Let the guard accept a gate's ledger lines.** Story 6. Blocked by: Review the state model. Add the `ledger` key in `concepts/bc-setup-project/body/checkout_status.py`, with its contract in `work-data.md` and `MIGRATIONS.md`. Done when each way to break the append rule is refused, each action that takes the key and each that does not is tested, and a request without the key behaves as before in the existing guard tests. Out of scope: the landing command, drain text, any other dirty file.
- [ ] **Close items and take a gate's ledger lines.** Stories 5–6. Blocked by: Review the state model; Land a reviewed step with one command; Let the guard accept a gate's ledger lines. Add the closing form; step landings send the key too; change the ledger text in `checkout-coordination.md` and the closing text in the source pages. Done when the closing and ledger cases pass, also at the stopping points; the sequence test for set-aside lines passes; and Home closing, Away closing and the reading checks for set-aside lines and for a replay or push with ledger lines hold. Out of scope: writing Outcome text, choosing which items are finished, any other dirty file.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 2, 1 with a reusable baseline | starting and final trees | shared across the drain | reviews |
| Review round (1–3 min each) | 5 | state model, then one per build step | both axes together | write fixtures |
| Worker build with pressure tests (6–19 min each) | 4 | one per build step | the guard key beside either of the first two | prepare the next packet |
| Pressure tests (under 3 min 23 s for five dry runs) | 12 | 5 sessions, old and new text; the 2 home ones with the kernel too | by step | draft the log |

## Notes

- This item changes the skill that builds it, and deployed skills are links to this checkout, so landed text is live at once. Before step 2 copy the installed `bc-ready-to-done` and `bc-setup-project` folders into the run folder and follow that copy to the end of the run, landing by hand. Never land this item with its own commands. Reread both skills before using them for other work.
- `388-one-command-clears-landed-drain-copies` changes `release-landed-copy.py` and the closing part of the same `SKILL.md`. This item calls only that script's existing `check` mode and changes nothing in the script. Rerun both its test file and 388's cases on the final tree.
- Order: while 388 is open, `Blocked by:` keeps every drain, attended or not, from picking this item. Once 388's steps "Release a proved list" and "Call it at drain closeout" are on the target branch, the driver may set the line to `nothing` and promote this item; 388's pilot with the owner need not be finished.
- Order changed, 2027-01-02 (agent choice): 388's closeout step stopped after four rounds because drivers copied values wrongly that this item's freeze command will write into `packet.json`. So this item goes first and that step is replanned on top of it. Nothing here needs text from that step: "388's cases" above means the test file of `release-landed-copy.py`.
- For both concepts account for every edge in `RELATIONSHIPS.md`, in both directions; update `concepts/relationships.json`, `CONCEPT.md` (provenance, test status), `index.md`, `CHANGELOG.md` and the log, regenerate the generated pages and run `python3 scripts/lint.py`.
- Second view: skipped, the trial's five plans are used up.
- Plan reviews before the replan, 2027-01-02: changes requested, then approved after the landing was redesigned to build its commit aside. Both parts that the second reviewer would have cut first are now gone.

## Replan notes

### 2027-01-02

Trigger: the state-model review on `51388ee1` (review-only step 1) requested changes. It walked 21 sequences; five new ones fail, in files that the command, a hand replay, a gate and a second driver all change. It asks for those states to be modelled before code, so fixing stopped after this one review. The first plan review had already blocked on the same requirement, resuming an interrupted landing (story 3).

| Sequence | Outcome it must reach |
| --- | --- |
| A landing finishes, then a replay gives its commit a new ID | the landing stays finished; no file is put back. Today's text deletes a landed file from disk |
| The next landing is cut off while its commit is being built, then `--continue` | never `already landed` for work that did not land, and never lands input that was replaced |
| `git merge --ff-only` is killed after the index, before the branch | the checkout ends clean at the old or the new commit |
| A driver dies between a replay and adding the set-aside ledger lines again | each line is there exactly once, or the closing commit refuses |
| The guard's phase stays protected, and another session has committed or edited a file | refused before anything moves |

Kept from the plan: freezing packets, building the commit aside and moving once, closing items, the `ledger` key. Ruled out for the replan: another round of adding rows by hand.

Owner's choice, 2027-01-02: stop and report. If the command is killed, it says what it finds and the agent follows today's recovery rules. Everything else approved stays: freezing a review packet, landing with the copy check, closing items, taking the gate's flaky-test lines. So the first three sequences are settled by taking automatic resuming out; the last two need one rule each.

**What changed.** The old model decided from a stored line and Git ancestry, and then acted. The new one reads only the present state and never repairs, so a wrong reading can no longer move or delete a file. This is a different approach, not more rows. If the same kind of fault comes back, its sequence test shows it: each one names a forbidden outcome, such as exit 0 for an earlier landing or a changed file after a report.

- Gone: `--continue`, `--keep-copy`, the `Landing:` line, putting files back, finishing a dead driver's move, exit 0 for earlier work, the rules for deleting a lock file or half a ledger line, the change to `resume.md`, and the resumed-landing pressure case.
- New: a look at the present state before anything else, with a report; one guard call before the move in every phase (`renew` where the phase stays); the move in a child process that outlives a kill of the command; a closing form that lists set-aside ledger lines still missing or repeated.
- A half-made move is an owner stop, as now: the guard has no way out of it. The child process makes it rarer.
- The ledger key became its own step, because it belongs to another concept and has its own tests.

Findings of the state-model review:

| Finding | Outcome |
| --- | --- |
| Critical 1, a replay turns a finished landing into an unfinished one | no longer reachable: no earlier landing is looked up. Sequence test 1 |
| Critical 2, a kill while building makes the next call act on an older landing | no longer reachable: nothing is stored before the move, and a call lands only its own input. Sequence test 2 |
| Important 1, index and files at L with HEAD at P | no longer made worse: the next call reports and changes nothing; owner stop. Sequence test 3 |
| Important 2, dying between a replay and adding the ledger lines again | resolved: the closing form compares with the set-aside commits and refuses until each line is there once. Sequence test 4 |
| Important 3, no guard check in phases that stay | resolved: the first look, and `renew` right before the move. Sequence test 5 |
| Minor 1, saves passed twice | resolved: nothing stored repeats them; the guard refuses before the move, exit 1, and the driver leaves them out |
| Minor 2, the ledger as a begun file | no longer reachable: there are no begun files |
| Minor 3, only the ledger staged | resolved: counted as part of the move, exit 3, owner stop |
| Minor 4, a Git child outlives the command | resolved: it inherits the manifest lock, so the next call is refused until it ends |
| Minor 5, a missing file in a half-made move | no longer reachable: nothing is put back; the report lists the path |
| Minor 6, filters and line endings | no longer reachable: no raw bytes are compared to decide on a repair; Git's own status decides |

### 2027-01-02, held after the third blocking review

The drain stops planning an item at its third blocking plan or model review in one request, whatever the progress, until the owner names the item. The three: the plan check of the first draft, the state-model review of `51388ee1`, and the plan check of this replan. The last one walked 17 sequences, most with the real guard: the state model holds and every earlier blocking finding is resolved or can no longer occur.

The owner named the item, 2027-01-02: go on with it, make the listed edits, have a reviewer read the changed lines, and build it. All seven are now in the text:

- **Blocking: three rules for the driver have no named check.** Add to the first row of the pressure table, before "`resume.md` still leads": "a stopped landing that is clean at the tip of its `protect` is reopened; with ledger lines in the checkout and a replay due, a closing commit with records only comes first and the gate runs again; after a closing commit for late lines, push again if the run had pushed;". Add to the land step's `Done when` "and the reading checks for a clean stopped landing", to the closing step's "and for a replay or push with ledger lines".
- Look, status check: "its status names this manifest and agrees with its last result by the guard's own rule (in `safe` the tip may be ahead by saves)". Read literally, today's words refuse every landing after an owner save.
- After the refusal list: "For a step, whether the patch still changes anything at P is checked before the records; if not, the answer is `nothing left to land`."
- Row "A finished landing whose commit a replay replaced", last two cells: "an ordinary landing; in `mutation` exit 3" and "nothing; in `mutation` `reopen`".
- `--close`: "move an item; with `--packet`, the linked item of an issue", and "`--close` with `--packet`" in the land step.
- Second landing command: "or a killed one whose move still runs", and "A commit hook that outlives a killed build works only in `landing-copy`; at worst the next call refuses, and the one after it lands."
- Row "The same, and a replay must come first": "If the target added ledger lines too, the replay stops on that conflict, as for any file."

The changed lines were approved the same day, with four small points, also in the text now.

## What happened

Observed 2026-12-31 on one project's drain of 29 to 31 December.

- 10 of 42 drain run folders held a hand-written landing script; the last four of that project also held one for review packets.
- Its landing scripts protected the checkout as `mutation` and reopened it with `"proof":"exact"` without running the copy check. No protect record used `landing`. 59 old working copies stayed on the machine.
- Seven refusals of the checkout guard were printed while the script as a whole reported success.

Observed the same day on that project's next drain:

- A gate that passes with a flaky test adds lines to the project's flaky-test ledger. The guard then refuses `protect` with "dirty checkout". Three times the chained commands went on and committed; once the commit held the ledger alone, because the closing script had stopped on an unexpected `## Outcome` heading.
- The driver reset its own unpushed commits and replayed them, which `checkout-coordination.md` forbids. Nothing was lost.

## Proposal

Approved by the owner, 2026-12-31: ship two commands with the drain skill. One freezes a review packet; one lands it (protect, apply, commit, record, copy check, reopen) and stops at the first refusal. Added the same day: the landing command also closes an item, and accepts a gate's own ledger lines as part of the closing commit.

- Would have prevented: the skipped copy check, and refusals hidden behind a success.
- Would not have prevented: copies kept for another reason, such as a builder checkout that changed after its review.

## Outcome
