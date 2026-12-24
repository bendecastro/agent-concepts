# A script removes a landed step's worktree, or says why it stays

Why: drivers repeat the landing by hand and omit cleanup. Finished builder worktrees and branches then pile up until someone proves them one by one.
Done when: after the driver records a landing, the bundled `release-landed-copy.py` checks the builder copy and removes a proven terminal worktree and branch at that boundary, or identifies what it kept and why. The driver still lands, snapshots, records proof and moves a continuing builder. Both work-item and issue projects can use the same command.
Stage: next
Held by: pi 2026-12-24-drain since 2026-12-24 14:45 UTC
Rounds: 4 blocking reviews, 2 replans
Replanning: the plan never says how to tell a finished leftover in Git's per-worktree folder from unfinished work, and three code reviews in a row found another file on the wrong side — decides: agent
Blocked by: nothing
Kind: tooling
Source: self-improve
Settled:
- The owner, 2026-12-24: plan the smaller form. The script only proves a landed copy and removes its worktree and branch; applying, committing and ticking stay with the driver.
Who else runs this: a Go service drops its last builder and ignored executable before the batch gate; an issue-driven mobile app without work items keeps a builder containing protected test output.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: make terminal cleanup repeatable without risking other work → one Git helper behind the existing proof, no landing framework or second manifest.
Plan review: approved by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-24, check of the corrected revision, no findings

[Requirements, state model, wording and checks](requirements.md)

## Evidence

Observed 2026-12-24 at `43b113e2`, in one drain session of a private project (2026-12-22 to 2026-12-24; private reflection report of 2026-12-24 on that session, proposal 1).

- **The incident:** at 14:14 UTC on 2026-12-24 the project had 261 worktrees, 246 of them made since 2026-12-22, and 145 branches not merged into its main branch. The run's log shows nine cleanup lines in that time.
- **The rule was there:** `concepts/bc-ready-to-done/body/SKILL.md`, "Release an exact landed copy", says to release the builder at the landing boundary. The driver wrote its own landing script and left that part out.
- **Harm:** a dashboard that reads the work items of every unmerged branch passed its 30 s limit and showed old data for about three hours. That the branches were the main cause is inferred, not measured. The cleanup later needed an agent of its own to prove each worktree.
- **How much is done by hand:** the session's scratch folder held 37 files named for landing and 26 for claiming, most written for one step. Two faults reached a commit or nearly did: a personal path in a tracked file (caught, amended) and a doubled line in the decision log.
- **How often:** throughout this one session. Other sessions were not counted: not known.
- **What it would not have prevented:** planning worktrees and scratch copies, which are not landed this way.
- **Existing cover:** the skill's text only; `scripts/` ships `publish-check.py` alone.
- **Watch for:** the proof must stay as strict as the text (diff hash, both tree IDs, ignored files), nothing is removed with `--force`, and project details (decision numbers, index scripts, commit trailers) come from the project, not from this script.
- **Cost (the filing agent's estimate):** about a day with tests on real worktrees; seconds per landing. The skill change needs the workspace's pressure test.
- **Overlaps:** no open draft.

## Steps

- [x] **Review the state model.** Blocked by: nothing. Files: `requirements.md` § State model. First challenge: try to delete a replacement branch after interruption between removals, or start a second step from an unverified snapshot. A fresh reviewer checks for missing states, ownership, orderings and mixed-version records. Done when: independent approval after fixing and rechecking any omissions. Out of scope: implementation, rule edits.
  Review: changes requested by bc-drain-reviewer 2026-12-24
  Review: approved by bc-drain-reviewer 2026-12-24
  Gate: pass no code gate needed at 44184808 2026-12-24
- [ ] **Prove and release one builder copy.** Blocked by: Review the state model. Files: in `concepts/bc-ready-to-done/`, new `body/scripts/release-landed-copy.py` and new `tests/test_release_landed_copy.py`; records in requirements. First failure: run Exact against a runnable keep-only command; it fails to report matching trees, not a missing file. Then drive the recorded terminal snapshot through removal and the remaining CLI cases one RED/GREEN cycle at a time. Done when: `python3 -m pytest -q concepts/bc-ready-to-done/tests/test_release_landed_copy.py` proves the CLI rows including interrupted cleanup, lint has no errors, and a disposable copy of the skill alone runs the command without project files. Out of scope: changing what the live driver does, real cleanup, manual snapshot or landing automation.
- [ ] **Call the helper before another step or stop.** Blocked by: Review the state model; Prove and release one builder copy. Files: `concepts/bc-ready-to-done/body/SKILL.md`, `body/resume.md` in that concept, its `tests/scenario-release-landed-copy-command.md` and dated results, records below. Freeze fixtures and grades first, run the old instructions once with the helper hidden, then replace the text, freeze it and run the new text twice. First expected failure: a rushed driver lands but leaves the terminal copy, or runs improvised cleanup without the helper; record actual baseline even if it succeeds. Done when: all changed arms in requirements § Pressure hold with artifact evidence, `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report no errors and the integrating session's gate passes. Out of scope: changing work-item landing, claims, gate timing or planning leftovers.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 2 in a drain, 1 with reusable baseline | starting proof and integrated result | share each across the drain | review model during baseline; closeout notes during final |
| Review round (1–3 min each) | 3 | model, destructive command, then driver behaviour | combined axes per step where allowed | prepare fixtures without changing review inputs |
| Worker build with pressure tests (6–19 min each) | 1 | rule step includes the runs below | all driver text together | review edge evidence |
| Pressure tests (under 3 min 23 s for five dry runs) | 21: seven sessions, once on the old text and twice on the new | five release sessions, one retention batch, one interrupted batch | run compatible fixtures together per arm | prepare catalog and log notes |

## Notes

- The draft was titled “One script lands a reviewed step and removes its worktree”. Its private observations are kept as evidence; private counts and causal attribution are unverified. Cut applying patches to the target, commits (including snapshot creation), ticks and decision-log edits from the script. They vary by source and the observed omission was cleanup. A cached apply into a disposable index only computes the required proof.
- This changes the drain itself. Keep this run on its starting instructions; test the candidate in isolation. No wait for `331-record-plan-and-build-drivers`: it changes `source-work-items.md`, whose Build steps 3–4 still use the same proof heading. Coordinate shared concept and release records with it and `338-publish-check-knows-linked-worktrees`; no shared implementation file.

## Replan notes

- 2026-12-24, request drain-2026-12-24-a: the model review at `20eeb98f` blocked (first blocking review in this request). `requirements.md` promises that a full old record resumes to the same removal, but the old text never defined how ignored files are counted, and old drivers counted one entry per ignored folder. A strict per-file count refuses such a record forever, where today's `resume.md` finishes the removal. Next: dispatch plan-340a, a planner, on that revision, to correct this mechanism only; then an independent plan check and a fresh model review.
- 2026-12-24, plan-340a, the replan of that entry (request drain-2026-12-24-a), agent decision: the ignored count stays in the check's report and the release record, but removal no longer takes or compares it. The only change it alone would catch is an undesignated ignored file appearing or going, and today's rule already lets such files be discarded. The protected-path check, clean status, snapshot tip and both tree IDs still carry the proof. Rejected: accepting either counting method, which adds a second method and catches nothing more.
  - Changed in `requirements.md`: three State model rows (failed proof, moved branch, full terminal record), the `remove` options, Proof steps 2 and 4, the CLI checks (a new old-record case: count 1, three files in one ignored folder) and step 4 of the replacement rule text. The steps in this plan stand.
  - The review's side note on a verified move: a resumed driver reads it from Git, as the builder tip at the recorded landed commit. The model and rule text now say so; no new record field.
  - The earlier plan approval (fix-verifier, pi · anthropic/claude-sonnet-5-6:medium, 2026-12-24, third check) covered the text before this change. `Rounds:` already counted this replan when the item was returned.
- 2026-12-24: the plan check of that revision approved it and confirmed no comparison of the count is left. Next: a fresh model review of the revised text for the first step.

### 2026-12-24

Second replan, request drain-2026-12-24-a, input revision `b992e138`. Three code reviews of "Prove and release one builder copy" blocked in a row, each on a new case of one requirement: "Keep a builder with an unfinished Git operation … even when its status and index look clean" (requirements § Proof and interface, 1). Nothing of the step has landed; its diff is kept.

| Review of the step | Case nobody modelled | Must end in |
| --- | --- | --- |
| First | `MERGE_AUTOSTASH` holds the user's uncommitted work after a squash merge with autostash; pending cherry-pick and revert in a reftable store | keep |
| Second | an empty `MERGE_RR`, `AUTO_MERGE` or `REBASE_HEAD` after the operation finished, `fsmonitor--daemon*`, another tool's cache file | remove |
| Third | `ADD_EDIT.patch`, a hand-edited hunk left by a failed `git add -e` | keep |

- Prior blockers: the first two groups are resolved in the kept diff, reproduced by the reviewers; the third is open. One smaller open finding: the monitor test leaves a `git fsmonitor--daemon` process behind when it passes.
- The mechanism recurs: each attempt was a list of file names built from the cases seen so far. A fourth list of the same kind is not a new approach. The driver should have stopped at the second review and sent one more fixer instead.
- Expected change, decided by the replan: one rule that decides every file Git can write in that folder, checked against Git's own source instead of examples; or a design that need not decide, because what is not known bookkeeping is preserved before removal. Name what each costs and buys.
- Offered to the owner as a cut, not taken: keep a builder only for an operation Git reports as unfinished, saved autostash or private refs, and ignore every other leftover file.

## Outcome
