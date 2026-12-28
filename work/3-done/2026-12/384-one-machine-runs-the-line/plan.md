# Restrict the line to one machine and protect a running drain

Why: A second checkout can look authoritative, and a rank commit, line save or progress write can invalidate the exact tree a drain must check.
Done when: Installed readers agree on the only writer; managed drains protect each required tip through recovery and admit verified writes between landings. Standalone projects need no private settings.
Stage: now
Blocked by: bc-agent-dashboard:273-pick-the-new-look
Kind: architecture
Source: bc-council-create-plan
Changes UI: Setup offers coordination explicitly; agents name the authoritative machine or the paused run and remedy.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: survive missing local state and interrupted Git writes → one committed mode, private routing and drain-owned local status, not a distributed lease
Plan review: approved 2026-12-28 by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high), second check of replan revision D, no findings
Who else runs this: a standalone library uses main-checkout checks without a dashboard; an unmarked documentation site with no line keeps ordinary rank and needs no status.
Rounds: 20 blocking reviews, 4 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–5. Have an independent reviewer other than the planner challenge [both tables](requirements.md#state-model), including transfer, mixed installs, driver commits and both crash windows.
  Done when: the reviewer approves states, events, orderings and recovery authority.
  Out of scope: implementation or substituting plan review.
  Review: approved by bc-drain-reviewer 2026-12-27
  Gate: pass no code gate needed at c026f2e1 2026-12-27

- [x] **Prove the checkout protocol on samples.** Blocked by: Review the state model. Stories 1–5. Run the [bounded probes](requirements.md#testing-decisions) first. Record the manifest event map, actual wait/liveness evidence, shared lock operation and order, routing and refusal vectors, and clean-tip result.
  Done when: each host has a reproducible supported path or named correction and disabled capability; the later steps have actual race and dirty-progress evidence to work from.
  Out of scope: live enrollment, changing an owner's settings, dashboard implementation.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Gate: pass sample probe on Linux and macOS, lint and index check at 011ccc19 2026-12-27

- [x] **Resolve one writer from committed policy.** Blocked by: Review the state model, Prove the checkout protocol on samples. Stories 1, 2. Implement the authorized setup/migration and installed generic policy reader through entry, drain, continuation and direct checkpoint paths. Ship synthetic settings and policy vectors. Keep managed writes and runs off until initialized and proved.
  Done when: fresh and migrated fixtures pass the authority table and generated checkout test for reading, setup and registration using HEAD and local evidence only. Verify the seven revision B outcomes below. Prove an independent standalone checkpoint, managed replica refusal, contradictory copies, uncommitted marker and missing binding. No private data in public output.
  Out of scope: automatic enrollment, failover or treating settings as a lock.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass targeted tests on Linux and macOS, lint and index check at 2c3755aa 2026-12-27

  Landed under revision B, which answers the brief below. For later: a settings version written `1.0` is refused by the installed reader but cannot be told from `1` in JavaScript; say "the integer 1" in the contract, or accept both, before managed writes are enabled.

  **Agent Rework Brief, 2026-12-27.** Deferred: the first review and three reworks are used up, and nothing of this step has landed. The last candidate passes its 524 tests. Still open, all in `sequence_policy.py`:
  - Git reads zero-padded tree modes (`0100644`, `040000`), the reader's own tree walk does not, so a marker there is missed. Found by both reviewers.
  - Names in the tree are encoded with the process locale. Under a Latin-1 locale a non-ASCII link target or folder is missed.
  - When `git cat-file` exits without an answer (an offline blobless clone), the reader crashes instead of answering `reconcile`.
  - The refusal of a damaged object has no test.

  Most blocking findings in all four rounds come from one requirement: finding an earlier marker anywhere in reachable history. Offered to the owner: read only the marker at HEAD, the registration and the status on this machine. That removes the history walk and its findings, lets Git's own path lookup return for HEAD, and keeps every refusal that rests on local evidence. It gives up two cases, both only on a clone never registered here: one whose committed marker was removed counts as ordinary again (rank only; line and run still need registration), and one whose marker was changed from managed to standalone can be registered as standalone. Either answer needs a changed plan or a new run: change the affected state-model rows and have the plan checked before building.

  The next step (protect) is built and its first review's findings are fixed, on top of the last candidate of this step; it has not been reviewed again. Both diffs are saved locally in validated recovery bundles.

- [x] **Protect and reopen the checkout.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy. Stories 2–4. Implement locked initialization, driver transitions and the cooperating writer contract in [Requirements](requirements.md), including non-landing commits. Exercise with rank and line peers on disposable checkouts.
  Done when: an outside commit while idle needs no status update; the first landed-copy proof reopens saves, intervening commits advance only expected tip and the next landing reconciles them. Immediate, early and final gates protect the right tips. Missing status never opens writes. Prove revision C’s five orders with generated real Git histories, including a landing after mid-run replay. Test one refusal per guard, including a forged landing tip, stale pre-save or wrong-action evidence, copied manifest, status replacement during a transaction, hidden commits beneath a save (including a revert) or replay replacement, inspection after outside movement in safe, more than one merge base, a changed holder on another item, and a claim that only an older replay target carried. Verify a second replay succeeds, and one whose target holds the gated tip but not the closeout.
  Out of scope: a second manifest, blanket batch-long pause, dashboard UI or automatic retries.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass targeted tests on Linux and macOS, lint and index check at 1586a4e0 2026-12-27

- [x] **Recover without relaxing the gate.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy, Protect and reopen the checkout. Stories 3–5. Wire recovery and the proved exact-tip checkpoint path into the owning workflow. Run the failure, pressure and installation matrix and publish the shared contract with the change.
  Build it in two parts under the [recovery and saved progress rules](requirements.md#state-model): first recovering a run, which can land on its own with checkpoints still refused; then saved progress. Tick with the second. Messages name the way out: reread after a stale revision, restore a full checkout when sparse, put back the newer manifest, reconcile the named bytes otherwise.
  Done when: both platforms demonstrate crash exclusion and verified release or explicit refusal. A real named fixture passes from checkpoint through clean closeout on the proved path; otherwise affected delivery stays disabled with the blocking evidence. Report every unproved combination, never as supported.
  Both parts pass revision D's walks as generated real Git histories, with a death or refusal at every write. Judge files, index, commits, manifest and status on disk, never helper verdicts. Forbidden:
  - Recovery: a phase, gate or save that the status proves is dropped; a run with valid receipts cannot be recovered; authorized restore cannot bring an idle checkout back.
  - Saved progress: progress or a Save is lost; an unexplained change is accepted; no documented call moves a checkout on, idle or in a run; a checkpoint changes HEAD or status, or is accepted in a protected phase; a landing is refused only because progress is outstanding.
  - Allowed exceptions, each refused with its remedy: a Save stopped before its commit; a killed writer's lock and temporary file, removed by hand; restore while another holder's claim stands on the branch. A lock, pin or manifest damaged from outside also stops for reconciliation by hand.
  A write that returns an error counts as a death at that point, also after its rename; no write quarantines the lock.

  One refusal test per guard. For recovery: status matching no result, status naming another run, HEAD without the status's tip or a later renewal's, unlisted or unverified save, live previous driver, exit that cannot be confirmed, missing authorization or absence proof. For saved progress: differing line without a receipt (also when a filter hides it), receipt of another checkout, damaged receipt, `base` mismatch, line matching none of the hashes, staged line or other index change, hidden-change flag, other dirt, protected phase, unexpected HEAD, stale revision, source changed before the write. For setup: a lock that is not empty or is a link. A checkpoint refused before its write leaves no receipt, or the earlier one unchanged. Also cover a line removed at HEAD and a checkout without one.
  Out of scope: new release rights, automatic lock breaking, moving existing work or enabling a shared deployment with old writers.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Gate: pass targeted tests on Linux and macOS for the recovery part, lint and index check at f8715077 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Gate: pass targeted tests and installed delivery on Linux and macOS for saved progress, lint and index check at a36074fd 2026-12-28
  Gate: pass scripts/gate at c71dafe8 2026-12-28

## Notes

This changes its own drain. Exercise isolated installed copies, not the live driver. Coordinate shared setup, continuation and drain edits with entry and break work. Supply the policy check independently of whether new discovery callers have landed; wire those callers on integration. The owner's dashboard consumes the contract later, not a prerequisite for testing it. Recheck the registered header dependency before pickup.

Known limit of the approved replay rule: every replacement tree must be readable by the installed index reader. If one commit leaves an item the reader rejects and a later one repairs it, replaying both is refused, and in the final phase the run stays protected with that reason. Nothing is lost. A driver that regenerates the index before each commit sees the error first.

Known limits of recovery and saved progress (revision D):
- The status check accepts a line put back by hand to HEAD's bytes, or to the bytes before the last checkpoint. A continuation still compares its revision and execution evidence. Raw edits are out of scope.
- A lost status cannot show which run was current, so a false absence statement can pick the wrong one. If the manifest also lost its newest receipts, recovery may not notice.
- Process start times come from `ps`. A stepped system clock can make a live driver look gone, so a successor must still confirm its exit.

## Replan notes

### 2026-12-27

Request `20261227T154415Z-line`, revision A. Original approved source: this item at `d9ec89b3` (plan review approved 2026-12-27); baseline: the unchanged setup, entry and drain at that commit. Binding: the state model's "Never fall back to standalone, unmarked or omitted-key default", "contrary prior enrollment" pauses affected writes and runs, and "Ordinary rank unchanged" for a verified unmarked project. Steps 1 and 2 stay valid. The policy step is built but not landed (candidate `refs/bc-drain/384-policy-candidate-4`).

Trigger: two blocking reviews in a row of "Resolve one writer from committed policy", both axes each time, on repository shapes the model never named.

- First review: a marker dropped or added inside a merge, or hidden by Git attributes, was not found, so a formerly managed project could register a standalone writer. Unmarked projects opened through a link, in a subfolder, on a detached HEAD, without commits or without Git lost ordinary rank with nothing against them. Required: the first is refused, the second keeps rank.
- Second review: accepting subfolders opened a new path. With `core.worktree` pointing at a parent folder, or in a subfolder of a managed repository, the committed marker at the top of the repository is never read and the answer is `setup` with rank. Required: read only. `log.diffMerges=off` still hides a marker added inside a merge. The refusal for a repository without commits but with leftover checkout evidence had no test.

Not a Level 3 candidate: the reader writes nothing.

DECISION: agent choice — stop deriving enrollment from Git's diffs and from the folder's shape. (1) Enrollment belongs to the repository. Find it by files: the nearest `.git` above the real project path. If Git reports another top level, the checkout is redirected and only reading is allowed. (2) Evidence is content: the text of the instructions file at the top of that repository, and of the project folder's own when it is a subfolder, in HEAD and in every commit reachable from it, read as blobs without diffs, attributes or log settings. (3) Everything else about the checkout (link, linked worktree, subfolder, detached or other branch, shallow, alternates) can only take away line authority, never rank, and never add anything. (4) An uncommitted change (settings, attributes, working files, environment) may only lower what is allowed; authorized registration is the one exception. A shallow history that cannot show the past keeps rank as today. Discriminating check: one generated test crosses checkout shape, where the marker was committed, how it went away and uncommitted influences, and judges each result from what the fixture did, not from the reader: ever enrolled never gives `setup` or a contrary registration; never enrolled and not redirected always keeps rank; no uncommitted influence raises permission. 2026-12-27.

Owner offer, filed as a question while the replan proceeds: read only the current committed setting and drop the search for earlier enrollment. That removes the hidden-merge, attributes and log-setting findings and the two registration refusals, not the redirect or subfolder ones.

Expected change: the affected state-model rows, the step's Done when, and the generated test in Testing Decisions. Nothing else.

Dispatch 1: planner, revision A, input the commit that adds this note.

Revision A, agent judgment 2026-12-27. Candidate 4 input audit (who can change it without committing → permitted effect relative to verified evidence):

| Input | Control and limit |
| --- | --- |
| Project argument, real path, links, work, nearest `.git`, Git top, directory/common dir, index, objects, alternates | Caller/filesystem owner → shape can remove line/run; redirected proof or copied registration removes rank too. Candidate accepted any ancestor as top. |
| Process environment, Git executable/config (including `core.worktree`, log/diff), worktree and info attributes | Caller, installer or local administrator → ignore for content or restrict; never substitute another repository or hide history. Candidate's `-m` obeyed `log.diffMerges=off`. |
| Refs, symbolic branch, HEAD, tip, parents, shallow boundary, grafts and replacements | Git user → can select existing commits without committing; verify actual tip and registration ancestry, never infer empty history from an unresolved HEAD or let a traversal setting suppress available parents. |
| Tree paths, modes, instruction blobs and linked targets; working instructions, staged bytes, cleanliness | Commit fixes content at its ID; local user can move refs, withhold objects or edit files/index → only verified committed content establishes policy; edits can veto, not grant. |
| Installed reader/index version, path and bytes; requested mode, branch, tip, agreement and dry run | Installer/caller → verify prerequisites, never take arguments, project copies or a digest alone as authority. |
| Common-dir registration (version, anchor, main, branch, mode, copy agreement) and status presence | Local writer → only authorized registration can establish identity; stray records restrict. Status cannot enroll; managed phase checks remain separate. Candidate skipped main-path contradiction when branch proof was absent. |
| HOME/XDG selection, private binding, shared settings/default, machine map and actual hostname | Caller, settings owner or host administrator → only verified private managed routing may select a writer, never enroll or override status. |

Walk against the revised model:

1. Unregistered managed clone redirected to parent or unrelated top → read only. No leftover registration to mask the wrong root.
2. Managed replica subfolder, own instructions absent or unmarked → read only by root policy; after removal → read only by root history.
3. Managed only in a merge, later dropped or replaced → read only, no standalone registration, even with merge output off or diffs hidden. Both merge parents alone would miss the merge tree.
4. Clean unmarked subfolder, link, detached or other branch, unborn or non-Git project → ordinary rank, no line/run.
5. Registered standalone with consistent ancestry on feature branch, detached or in a verified linked worktree → rank only besides reading. A copy carrying the original registration at another path → read only, even detached. Branch checks still gate line/run.
6. Truly unborn with either registration or status alone → read only. Test each separately without refs so the empty-history path actually runs.

DECISION: driver, agent choice, 2026-12-27. Report the commit named by HEAD as the revision and judge only its reachable history. Enrollment confined to another branch or later than that commit does not count: a clone that has not pulled cannot see it, and scanning every ref would let an unmerged branch stop ordinary work. An enrolled checkout moved before enrollment still reads only if registration or status remains. Line and run require the registered branch.

Changed the policy model and unfinished policy acceptance, not the landed protocol or trial count. The generated cases use fixture facts, not Git's diff output or the reader's baseline verdict.

The driver made the header, index and two paragraph moves, which the planner role cannot write.

Dispatch 2: independent plan check of revision A, input this diff against the commit that adds this note.

Dispatch 2 returned changes requested (blocking review 4; plan check A, the first plan review to block). Prior mechanisms: enrollment hidden from the reader is resolved in the model but only partial in its proof, because the generated test may drop a marker by ordinary commits only, which both rejected readers pass; ordinary rank lost without evidence is resolved except where `AGENTS.md` is itself a link, which has no stated outcome; untested refusals are resolved. New: which earlier markers count as contrary was left open. Same approach, because reading content at every commit settles all three once it says how links and history are read.

DECISION: agent choice, 2026-12-27.

1. Enrollment and its removal or replacement are crossed independently in the generated test: each by an ordinary commit or inside a merge, including a merge that keeps the other parent's file.
2. Linked instructions (root or project `AGENTS.md` committed as a link) are read through the link, at HEAD and at every reachable commit. A target without a marker, a missing target or one outside the repository changes nothing: ordinary rank stays. A marker found through a link, now or earlier, is evidence but never a valid enrollment: read only, reconcile. The link shape joins the generated test.
3. Contrary history depends on what HEAD says. No marker at HEAD: any earlier marker means lost enrollment, repaired by committing the marker again. Standalone at HEAD: only an earlier managed marker counts, so a corrected typo does not. Managed at HEAD: earlier markers do not matter, so an approved move from standalone to managed works. Leaving managed mode is not supported by this version.

Dispatch 3: planner, correction of revision A (same replan), input this candidate.

Revision A correction, walk 3: cross ordinary and merge-only managed enrollment with ordinary and merge removal or standalone replacement. A merge keeping the other parent’s file exposes the first reader; enrollment and loss both in merges with `log.diffMerges=off` expose candidate 4. All read only; no standalone registration. Linked instructions with unmarked, missing or external targets preserve rank absent contrary evidence; a linked marker at HEAD means read only. For earlier linked and regular markers alike, any marker then absence requires restoration; typo → standalone and approved standalone → managed pass the history check, managed → standalone fails.

The driver placed the planner's two replacement sentences in the sections its role cannot write.

Dispatch 4: independent plan check of the corrected revision A, input this diff against `46d31e1c`.

Dispatch 4 returned changes requested (blocking review 5; plan check A corrected, the second plan review to block). Both earlier plan findings are resolved in substance: removal inside merges is crossed, and linked instructions have outcomes. One new path, caused by point 2 of the last decision: a marker once committed through a link could never be repaired, because history stays. Material progress and a concrete fix, so continue.

DECISION: agent choice, 2026-12-27; replaces point 2 where they differ. Only a marker through a link at HEAD refuses by itself and is never valid enrollment. Earlier markers count by one rule, whether they were in a regular file or behind a link: unmarked HEAD, any earlier marker is lost enrollment; standalone HEAD, only an earlier managed marker is contrary; managed HEAD, none are. The repair is one valid marker committed in a regular root `AGENTS.md`. Linked history is still read, so a linked managed marker followed by an unmarked or standalone file stays read only.

Dispatch 5: planner, second correction of revision A (same replan), input this candidate.

Blocking review 6 is the first review of the next step, Protect and reopen the checkout, built early on an unlanded copy; it does not concern this revision.

Dispatch 6: independent plan check of the second correction of revision A, input this diff against `46d31e1c`.

Dispatch 6 approved the revision (diff sha256 `db610c053974679b2e9b8f6899ab11ccf15f03e4ee802cc74a9c337eae005c85`), no findings.

Request `20261227T202039Z-one-machine`, revision B. Input: this item at the commit that adds this note. Baseline and binding requirements as in revision A, except where the owner's decision changes them.

OWNER DECISION, 2026-12-27: check only the current Sequence coordination setting, plus what this machine has recorded. Drop the search through history for an earlier one. Accepted loss, only on a copy never registered here: a project whose committed setting was removed counts as ordinary again (rank only), and one changed from managed to standalone can be registered as standalone.

DECISION: driver, agent choice, 2026-12-27; replaces both earlier decisions where they differ.

1. Enrollment is the text of the repository's top `AGENTS.md`, and the project folder's own when it is a subfolder, in the tree of the commit HEAD names. No other commit is read for enrollment. The one exception stays: a registration on this machine names the commit it approved, and that commit must still be an ancestor carrying the same setting.
2. Local evidence keeps its force: an unmarked HEAD with a leftover registration or status only reads, and so does a registration whose policy differs from HEAD's setting. This is what protects registered machines.
3. Links are followed inside HEAD's tree with Git's own path lookup. A setting reached through a link refuses by itself; an unmarked, missing or outside target changes nothing.
4. A HEAD, tree or instructions object that cannot be read, or Git ending without an answer, is `reconcile`, never an absent file and never a crash.
5. Line and run still need full history and the registered branch. A shallow copy keeps rank.

Expected change: the enrollment paragraph, the state-model rows that name history or earlier markers, the generated test, and the step's Done when. Nothing else; the rejected history cases leave the tests with the search.

Dispatch 7: planner, revision B, input the commit that adds this note.

The driver made the header, index and two paragraph edits, which the planner role cannot write.

Revision B, 2026-12-27. The policy table and unfinished reader step now distinguish identical HEADs by local evidence, not by searching prior commits. Candidate 6’s `prior_marker` in `decide` and `enroll` would still refuse walks 1 and 3. Keep the registration check, not that search.

Reader inputs and limits (`sequence_policy.py`, candidate 6):

- Project path, links, work and Git paths, nearest `.git`, physical top, common directory, index, objects, alternates and shallow boundary: shape can deny line/run; redirects or grafts deny rank too.
- Refs, HEAD, branch, trees, root and project instructions and link targets: select revision and committed policy. Only a regular root marker enrolls. Missing proof restricts; no substitute objects.
- Environment, Git configuration, attributes, working and staged bytes, cleanliness: never grant. With no commit a working marker can veto rank.
- Registration version, main, branch, approved commit and ancestry, mode and copy agreement: only authorized matching registration establishes identity. Contradictions veto rank. Status presence can veto; verified managed phase gates writes, never enrolls.
- Installed reader and trusted index version, path and bytes: missing or unsupported proof disables affected operations. Requested mode, branch, tip, setup/register choice and agreement must match verified prerequisites; dry run writes nothing.
- HOME/XDG, private binding, shared settings, default, machine map and actual hostname select or deny the managed writer only. No fallback; standalone needs none.

Walks (otherwise valid checkout, no leftover status unless stated):

1. Unregistered, setting removed → ordinary rank and setup, no line/run.
2. Registered, setting removed → read only, reconcile even without status.
3. Unregistered, managed → standalone → rank only until explicit registration; then eligible for local line/run under v1 checks.
4. Registered managed, HEAD standalone → read only, no standalone registration.
5. Registered standalone, HEAD managed → read only, reconcile before managed use.
6. Shallow unmarked and unregistered standalone copies → both retain rank, neither line/run.
7. Offline blobless copy lacking required HEAD content → read only, `reconcile` even if Git exits silently.

Dispatch 8: independent plan check of revision B, input this diff against `2c3755aa`.

Dispatch 8 approved the revision (diff sha256 `1af44f3f6285b558f1ede3c0275d1ee32dc26da0a722fd90029ca2741420b69a`), no findings. Two cautions for the builder: Git's lookup prints the same answer for an absent path and an unreadable folder behind a link, so check a second way; and keep `--no-replace-objects` on every read, with a test.

### 2026-12-27 — protect step, revision C

Trigger: the second blocking review in a row of "Protect and reopen the checkout" on event orders the plan or the build did not cover (candidate `955cdc725670fe18d154f0f80e6de35d457662744fb363c4c12ffe853a4c91d0`, Spec and Standards). Fixing stops; the plan of replay and claim release changes first. Nothing of this step has landed. The policy step is not affected.

Orders that failed, and the outcome each must reach:

1. A claim is recorded, then the target moves, then the claim is replayed. Mapped in the driver event map, not built: replay works only in `final`, and `final` never returns to work. The run must get back to `safe` after proof.
2. The same with nothing of the run committed yet: a plain fast-forward onto the new target has no accepted call. It must have one.
3. An owner rank or line save is committed while idle and not pushed; then a run starts; then the target moves. Replay demands that the new target contains the run's first tip, which it cannot. The run must be able to finish with that save kept.
4. Another holder's claim arrives with the new target. Release refuses any `Held by:` line, whoever holds it. The run must release with that claim untouched, and still refuse to release with a claim of its own.
5. A second replay after the first. It works; no test would notice if it broke.

DECISION: driver, agent choice, 2026-12-27.

- The start of a replay is computed, not remembered: the merge base of the recorded tip and the new target. The pairs cover every commit from there to the recorded tip in order, whoever made it and whenever. No pairs means the recorded tip is itself in the new target. This one rule replaces the run's first tip and the previous target as bases, and covers orders 2, 3 and 5. A merge commit in that range, or more than one merge base, stays refused.
- Replay is accepted in `mutation` as well as `final`, with the same proof. From `mutation` the ordinary `reopen` leads back to `safe`. `final` still never reopens.
- Release refuses only claims this run is responsible for. A `Held by:` line that already stands in the new target the run was replayed onto belongs to someone else, unless the run's own manifest records claiming that item (first written as "names that item"; corrected before the plan check, because a selected item that someone else claims first would block release for good). Setup and start stay strict and say whose claim stops them.
- Before the text is final, test the rule on generated histories with real Git: idle saves pushed or not, starts, claims, landings, saves while safe, pushes from elsewhere with and without a claim, replays in both phases, a rejected publication, release. Forbidden: a healthy run with no accepted way to idle; a saved order or line change missing from the end result; another holder's claim changed; a release with a claim of the run's own; writes open while a check needs the tip.

The untested guards the review names get tests when the step is built again; they need no plan change.

Offered to the owner, since both reviews block on it: let the driver alone compare replayed commits and have the helper only record the new tip. Work goes on with keeping the proof.

Expected change: the replay and claim-release rows of the driver event map, the two rows and the paragraph on checkout status in requirements.md, this step's Done when. Request `20261227T202039Z-one-machine`, dispatch 20: planner, revision C, input the commit that adds this note.

Revision C, 2026-12-27. The first two landed steps and their evidence stand. The three replay and claim-release rows of the driver event map are replaced; the other transitions stand. Candidate 2’s `advance` requires final, nonempty pairs and ancestry from the start or prior target; `unclaimed` rejects even imported claims. These walks distinguish those checks from the revised model.

Walks: B base, S idle rank save, A safe line save, C claim, L landing, K closeout, T and U successive teammate targets. A prime marks the replacement on the new target. M means safe → mutation → proof → reopen → safe with no pending check. F means replay in final → fresh gate → closeout → publication → release to idle on success, without reopening. Each list starts after the named merge base.

1. Start B, record C and reopen; target B–T. Base B, M with C:C′ → T–C′; dispatch and land L normally.
2. Start B, target B–T–U. Base B, M with [] and HEAD U; work continues even across two commits.
3. B–S unpushed, start S, land L; target B–T. Base B, landing → F with S:S′, L:L′ → T–S′–L′; rank kept through release.
4. B–L passes final, records K, push rejected by B–T carrying another item’s claim. Base B, publication → F with L:L′ → T–L′; after pass write K′, not K:K′. Leave that holder unchanged; release succeeds, next start names and refuses that holder. With an outstanding claim the manifest records as this run’s, release refuses even if the line stands on T. An item this run selected but never claimed, claimed by someone else on T, does not stop release.
5. After walk 1 at T–C′ save A; target T–U. Base T, M with C′:C″, A:A′ → U–C″–A′. Continue to landing; neither B nor C is the start.
6. Push S before starting at S, land L; target B–S–T. Base S, landing → F with L:L′ only → T–L′; S already stands once.
7. After walk 3’s first replay but before gating, T advances to U. Base T, stay final for S′:S″, L′:L″ → U–S″–L″, then finish F. The original unpushed S is not an ancestor of U.
8. B–L versus B–T editing a distant line of the same item. Base B, M with L:L′ preserves both edits if the reviewed diff still matches. Apply the replay rule in requirements.md to conflicts (walk 15); a changed reviewed diff stops in mutation before reopening.
9. B–S versus B–T independently containing S’s change. Base B, M with S:S′ where S′ is an explicit empty commit on T; [] would drop a pair. Likewise B–L versus T containing L: L:L′ with empty L′ satisfies replay-tree proof, but D’s changed reviewed diff stops the driver in mutation under the old approval.
10. B–C and B–S joined by merge J versus B–T. Base B, safe → mutation, no valid linear pairs through J; refuse and stay protected. Likewise refuse without a unique base.
11. B–L passes final, records K; the push is rejected by B–L–T, whose author had fetched L. Base L is the pre-closeout tip, publication → F with [] and HEAD T, then a fresh gate on T, fresh closeout and retry. K is not in T, and must not be paired.
12. B–C–G (recorded give-back) versus B–C–G–T (another holder claims that item). Base G, M with [] and HEAD T. Release from safe succeeds: this run never added T’s holder line. Against B–T instead, C conflicts with T’s claim and replay is refused.
13. B–C versus B–T, claims of adjacent items. Base B, M with C:C′ → T–C′. Only the index conflicts; regenerate it for C′. Both holders remain; work continues.
14. Start at unpushed B–S, land L; teammate claims another item on B–T. Base B, landing → F with S:S′, L:L′ → T–S′–L′. Resolve the index conflict at S′, check each replacement’s index and release with rank and teammate’s claim intact.
15. B–S versus B–T, different edits to the same `work/order.md` line. Base B, refuse S:S′ in either phase. Abort cleanly back to S; no replay recorded. From safe → mutation, prove unchanged with no pending check and `reopen` to safe. In final stop protected, naming `work/order.md`.

Trial, 2026-12-27, on a disposable copy of candidate 2 with real Git and both writers: 23 generated histories, 22 with a replay. Unchanged helper: 16 failed, among them all four orders the review found. Under the rule: 22 passed, and all 107 existing checkout tests. The remaining one was walk 11: the trial measured the empty list against the closeout instead of the pre-closeout tip. Walk 12 came from reading the trial’s claim check, which compared items instead of lines; it was not run. Of 15 deliberate breaks, 12 were caught; the three missed (an older replay target, more than one merge base, a changed holder) are now named in the step.

Driver clarification: keep candidate 2’s pre-closeout boundary and regenerate K after the new gate; empty replacements do not bypass the driver’s existing reviewed-diff comparison. Neither requires new state.

Dispatch 22, plan check of revision C (diff sha256 `d1864f9a51a5478253dcc250e43d7a56113f397cde03fb7bcce0f49ebc0a81ca`): changes requested, blocking review 11. (Review 10 was the policy step's first review under revision B: outdated shared vectors, two untested rules, odd link names. It is in rework and changes no plan.) New path: claims and rank saves on both sides also rewrite the generated work index, so replaying one onto the other always conflicts in `work/README.md`, and the text refuses every conflict. The built candidate already allows that file when it equals what the installed index reader writes for the tree; the text never said so, and the trial's claims did not rewrite the index. Minor: walk 12 names no merge base, and in its natural reading the claim itself conflicts. Prior findings: mid-run replay and the untested guards resolved; the foreign claim and the unpushed save partial, for the index alone.

Why continue: the rule for bases, phases and claims held; what is missing is one exception that is already built and tested. Discriminating check this time: the trial is repeated with claims and saves that rewrite the index on both sides.

Dispatch 23: planner, correction of these two findings only. Same revision C, no new replan. Dispatch 24: the trial, extended.

Dispatch 23 corrected both findings (requirements.md grew by 159 words against the base). Dispatch 24, the extended trial, with claims, give-backs, saves and closeouts that rewrite the index on both sides: 38 generated histories and the 107 existing checkout tests passed, and every healthy history reached idle. It includes walks 11 to 15, two rejected publications in a row, a target holding part of the run's commits, and a run that ends without a landing after a replay. Stale or hand-edited indexes were refused. All 25 deliberate breaks were caught, among them the three the first trial missed. Limits: bounded linear histories, one landing each; an interruption in the middle of a replay is not modelled and belongs to the recovery step.

Dispatch 25: second plan check of revision C, after the correction.

Dispatch 25 approved the revision (diff sha256 `f6bf0c3a56ec58f1d48d10b7e86594c762f030bf9733faf5cf92760713a08826`), no findings. For the builder, from its side notes: the drain's own page still says to stop on the first conflict and needs the index exception; rewriting a review range compares patch IDs, which a regenerated index changes, so compare without the index; a commit that changes hand-written text around the index table must not lose it in a replay. Blocking review 12 was the policy step's second under revision B: the shared vectors did not say which refusal wins. In rework, no plan change.

### 2026-12-28 — recovery step, revision D

Trigger: two blocking reviews in a row of "Recover without relaxing the gate" on event orders the build did not cover. The first was of recovering an interrupted run (candidate `40d715eb254dfbeea51a80e74dc9e84b6b86e92f`), the second of saved progress on a managed checkout (candidate `ca0fa1346ef70d2f508b9cb12187a332bf9dd3cd`), each on Spec and Standards. Nothing of this step has landed. Its first part was rebuilt within the approved text (the manifest's last receipt is the truth, the status a copy of it), but its re-review blocked again, so this revision covers both parts; see "Addition" below. Fixing stops on both.

Orders that failed there, and the outcome each must reach:

1. A checkpoint is interrupted, or refused after it wrote its receipt, while the checkout is idle. Every later call refuses, and only a run can settle it. The next ordinary call must go on, with the old or the new progress kept exactly.
2. A line Save commits and dies before it retires the receipt. The next call must go on from the committed line.
3. A run with progress outstanding lands a change whose working file legitimately differs from the stored blob (line endings), or a submodule. It is refused after the commit and the run stays protected. Progress must not make a landing fail that passes without it.

DECISION: driver, agent choice, 2026-12-28. Take state away rather than add a settling call.

- A cooperating writer holds the checkout lock for the whole write. Whoever holds that lock therefore knows an unfinished write has no living writer.
- The receipt names the checkout, the hash of HEAD's line (`base`), the bytes before (`prior`) and the bytes after (`after`). It is written durably before the line is replaced. It has no phase and no confirmation. While HEAD's line still matches `base`, a line file equal to exactly `prior` or `after` is verified progress for any call in any phase; anything else is refused and left alone. Orders 1 and the same order inside a run need no recovery step.
- When HEAD's line no longer matches `base` and the line file equals HEAD's line, a commit has replaced the progress: the checkout is clean and the receipt is spent. The next checkpoint replaces it. Any other mismatch is refused. This covers order 2.
- Everything else must be clean as without progress: no hidden-change flags, the index equal to HEAD, nothing else in `git status`. Drop the comparison of every tracked file's bytes. It is not what makes progress safe: the same filtered edit passes today without progress.
- Drop the checksum and the new lock identity format. No project is enrolled, an older helper already refuses a modified line, and path and hashes catch a foreign or damaged receipt.
- A line file that differs from HEAD without a receipt stays refused, by comparing its bytes, because a Git filter can hide it.
- Messages name the right way out: reread after a stale revision, restore a full checkout when sparse, reconcile the named bytes otherwise.

Forbidden outcomes for the generated histories, judged from files, index, commits and status on disk: saved progress or a Save lost; an unexplained change accepted; a checkout, idle or in a run, that no documented call can move on after a crash or refusal at any write; HEAD or status changed by a checkpoint; a checkpoint accepted in a protected phase; a landing refused only because progress is outstanding.

The untested guards and the preflight page named in the reviews are corrected when the part is built again.

Offered to the owner, since both reviews block on the same requirement, that the tool itself can carry on after any interruption: leave interrupted writes to be sorted out by hand. Work goes on with keeping it.

Expected change: the idle and safe rows and the paragraph on checkout status in requirements.md, this step's text and Done when. Request `20261227T202039Z-one-machine`, dispatch 43: planner, revision D, input the commit that adds this note. A trial of the rule on generated histories runs beside it (dispatch 44).

**Addition, recovering a run.** The re-review of the first part (candidate `6db9c1bb326848f9e30e0574041c4906f230ce65`, Spec and Standards, blocking review 16) blocked on orders no earlier review named, the second time in a row for that part. Orders that failed, and the outcome each must reach:

1. The manifest lost its newest receipts (an old copy written back) while the status is intact and further on. Refuse and stay protected.
2. A line Save advanced the status in safe, then HEAD was put back by hand. Refuse: a verified save is missing.
3. The manifest holds a line that is no valid request (a refused one, or ordinary text beginning with "Checkout: "). A run whose receipts are all valid stays recoverable.
4. The status is lost in idle after the owner committed. Authorized restore works at the present HEAD.

DECISION: driver, agent choice, 2026-12-28.

- Receipts alone are the history. Recovery reads owner, successor and result lines, plus the one request it was called with, and does not look for the request behind an older receipt. A death between Git and its receipt is proved by the successor's own request, as built. An empty `interrupted` is the same as none.
- A readable status is a copy of one of this run's receipts; in safe its tip may be further on by verified saves. If it matches none, the manifest is incomplete: refuse, whatever is authorized. If it matches an older receipt than the last, the last one counts, as built.
- In safe, HEAD must be reached from the last receipt's tip by listed, verified saves, and the status's tip must lie on that path.
- With the status lost and no unfinished run in the given manifest, restore asks for exactly the proof that first setup asks for, at whatever clean HEAD the registered branch has. The old tip is not compared.
- Known limits, stated: which run was current cannot be told from a lost status; start times come from `ps`.

DECISION: driver, agent choice, 2026-12-28, on the planner's walks. Four places where the two rules above gave a wrong answer; these rulings replace the sentences they contradict.

- *Line back at an old HEAD.* HEAD's line A; checkpoints B, then C; a Save commits; an ordinary commit reverts it to A. HEAD and file are both A and Git is clean, but `base` matches again and A is neither `prior` nor `after`: refused by every call. The disk is identical to a line reset by hand, so the rule cannot separate them. Ruling: a line equal to HEAD's is always clean.
- *Status tip on the path.* Start at T0, Save S1 publishes, Save S2 dies before the status, a recovery writes its receipt at S2 and dies. The status's S1 is not on the path from S2 to HEAD, so a healthy run was refused for good. Starting at a renewal's receipt would also skip the driver's review of the saves before it. Ruling: list saves from the last receipt that is not a renewal; HEAD must contain the status's tip and every later renewal's.
- *Finished run, lagging status.* A release or restore writes its receipt and dies; the owner then commits. The status is readable, so the "lost" rule did not apply, and recovery refused the moved HEAD. Ruling: publish idle at any clean HEAD that contains that receipt's tip. The status must still match one of this run's receipts.
- *Smaller cases.* A power cut can leave half a result line. Its status was never published, so owner, successor and result lines that cannot be parsed are skipped, in ordinary calls too; a lost published one still shows as a status that matches nothing. An idle status beside an unfinished manifest means `start` died before publishing: repeat `start`, never `recover`. A driver that has exited but is not yet reaped by its parent counts as gone. An overdue check-in alone is no damage.
- *Failed writes and first setup (plan check, blocking review 17).* The landed protect step quarantines the lock (one byte) when a folder sync fails after a rename, and refuses everything afterwards; both candidates kept that, so one disk error closed an idle checkout or a run with valid results for good. The quarantine dates from when the status was the truth. Now both possible files are decidable: a run's last result settles an old or a new status, a missing first status is restored, and the line equals `prior` or `after` under the old and the new receipt. Ruling: no write quarantines; it reports the error and changes nothing else. A lock found nonempty is outside damage and stays refused. First setup that died between lock and pin: authorized `init` finishes an empty, unpinned lock when no status exists; the pin is written to a temporary file and renamed, so it is whole or absent.
- *Exceptions to "a documented call moves it on".* The three named in Done when keep their approved reconciliation by hand. Automatic lock breaking stays out of scope: an editor that takes only the sibling lock may be alive.
- Sync the line's folder before reporting success or writing the next receipt. Otherwise a power cut after the second receipt can undo the first rename and leave A, which that receipt does not name.

**Walks, saved progress.** Letters are whole line files; a receipt is written base/prior/after. "Clean" lets the next ordinary call continue. Idle and safe give the same answer for a checkpoint, because it changes neither HEAD nor status. After a hard kill the sibling lock and temporary file go first, by hand.

| Order | HEAD, receipt, file | Answer |
| --- | --- | --- |
| First checkpoint dies before the line is replaced | A, A/A/B, A | Clean, old progress |
| First checkpoint dies after it | A, A/A/B, B | Clean, new progress |
| Second checkpoint dies before | A, A/B/C, B | Clean, earlier progress |
| Second checkpoint dies after | A, A/B/C, C | Clean, new progress |
| Refused after the receipt, another file appears | A, A/B/C, B or C | Refused for that file only; clean once it is gone |
| Save D dies before its commit, file not yet replaced | A, A/A/B, B | Clean |
| Save D dies before its commit, file replaced | A, A/A/B, D | Refused, kept; reconcile with the retained draft |
| Save D dies after its commit | D, A/A/B, D | Clean, receipt spent. Idle continues. In safe the status is behind HEAD: `recover` with the retained draft, as built |
| The same later, before or after the status update | D, A/A/B, D | Same disk: spending writes nothing |
| Next checkpoint E after that | D, D/D/E, D or E | Clean |
| Rank commit | A, A/A/B, B | Clean; HEAD's line did not change, only the expected tip moves |
| Landing | A, A/A/B, B | Clean; recorded and reopened as without progress |
| Landing adds a CRLF file, or a submodule | A, A/A/B, B | Clean: `git status` shows neither. A dirty submodule is refused as without progress |
| Replay in final, line unchanged | A, A/A/B, B | Clean at the new tip |
| Replay in final, target changes the line to E | A, A/A/B, B | Git refuses to move the checkout over B, HEAD stays. A conflict on `work/sequence.md`: stay protected and name it. If HEAD is forced to E, the file B is refused |
| Dead driver recovered with progress outstanding | A, A/A/B, B | Clean in any phase; recovery touches neither receipt nor line |
| Checkpoint back to exactly HEAD's line | A, A/B/A, B or A | Clean both ways |
| `prior` equal to `after` | A, A/B/B, B | Clean. An unchanged checkpoint writes no receipt |
| Line reset to HEAD by hand | A, A/B/C, A | Clean (known limit) |
| Save reverted by a later commit | A, A/B/C, A | Clean |
| Line removed at HEAD and on disk | none, A/A/B, none | Clean, receipt spent |

Checked on 2026-12-28 with Git 2.56.1 on Linux: a scratch model of the first wording of this rule on real repositories gave these answers for the file states above, except the two rows with A/B/C and file A, which it refused; the ruling changes them and was traced, not rerun. The trial covers the helpers themselves.

**Walks, recovering a run.** T is the start tip, S1 and S2 later saves, M a recorded commit, X an outside commit. All were traced against the rule and candidate 2's code, not run.

| Order | On disk | Answer |
| --- | --- | --- |
| Manifest lost its newest receipts | Results: start (safe, T). Status: final, T | Matches no result: refuse, stay final. Put back the newer manifest, then recover |
| Save known to the status, HEAD put back | Last result safe T, status safe S1, HEAD T | HEAD lacks S1: refuse. Move HEAD back to S1, then recover listing S1 |
| Refused request or ordinary "Checkout: " text | Results valid | Not read. Recover; the call's own request must be the last such line |
| Status lost in idle after an owner commit | Last result release at T, HEAD X | Restore with first setup's proof at X → idle. The same without any run in the manifest |
| Two dead recoveries in a row | Results: protect final T, recover, recover. Status: copy of the first | An older result matches, the last counts: final at T after the latest successor's exit is confirmed |
| The same in safe after saves | Results: start T, recover S2. Status safe S1, HEAD S2 | HEAD contains S1, nothing to list: safe at S2 |
| Renewal after a peer save | Results: start T, renew S1. Status and HEAD S1 | List S1 from T, not from the renewal: safe at S1 |
| The same, HEAD put back to T | Status S1 or lost | HEAD lacks the renewal's S1: refuse |
| Status older than the last result | Results: protect mutation T, record M. Status mutation T, HEAD M | The last counts: mutation at M |
| Status names another run | Any | Refuse and name that run; recover it from its own manifest |
| Release dies before idle, then an owner commit | Last result release T, status closeout T, HEAD X after T | Idle at X. If X lacks T: refuse |
| Restore dies before idle, status lost | Last result restore, HEAD T or X | Restore again with the same proof → idle |
| Restore of an abandoned run dies, status intact | Results: start T, restore T. Status safe T | Matches start; the run is over: idle at any clean HEAD containing T |

What tells this revision apart: earlier checks asked whether a call accepts what the last one left. These name the bytes and results on disk after each death, also with a second death or an ordinary commit on top.

Revision D, 2026-12-28, planner. Changed: the idle and safe rows, two paragraphs on saved progress and recovery and the named-delivery sentence in requirements.md; this step; the known limits. The driver event map needed no change: no row contradicts the decisions. Landed steps and their evidence stand.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 5 initial | Model and four step results | Review both writers per transition | Inspect unaffected fixtures |
| Disposable trials (unknown) | 2 passes per platform | Probe then integrated race/recovery | Include named delivery and clean gate in each | Grade completed platform traces |
| Pressure (under 3 min 23 s for five dry runs) | 12 initial | Six blind/new pairs | Freeze per scenario | Check synthetic vector portability |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare rollout evidence |

## Outcome

### Landed 2026-12-28

A project can name one machine as the only one that starts and records work on its saved line. The setting is `Sequence coordination: managed-v1` in the committed `AGENTS.md`; each machine keeps its own registration beside the repository. Without the setting nothing changes.

- **Who may write** (`1586a4e0`): one reader answers read, rank, line and run for every caller and never falls back to a weaker mode.
- **Protected checkout** (`c5a35cd1`): a run holds the main checkout while it lands, checks and publishes. Rank and line saves get through between landings, never during them, and commits redone on someone else's push are proved complete before the run goes on.
- **Recovery** (`a36074fd`): after a crash the next call or a confirmed successor carries on from the run's own records. What cannot be proved is refused with the way out.
- **Saved progress** (`2ee838d9`): the place in the line is kept uncommitted on a managed checkout, survives a stop at every write, and never blocks a landing.

Checked on Linux and macOS: 1169 tests of the seven affected files, an installed run of one item through closeout on each, and safeguards broken on purpose. Agent dry runs are one per case.

Known limits: a line put back by hand to the committed text is accepted; a lost status cannot show which run was current; a stepped system clock can mislead the check that a driver is gone, so a successor confirms its exit; a save stopped before its commit is sorted out by hand. Replay was proved on short, linear histories. No real project is enrolled, and the dashboard has not used the shared contract yet.

### Checkout samples, 2026-12-27

[Probe results and rerun](../../../../concepts/bc-ready-to-done/tests/sequence-coordination-probes.md): Linux and macOS both support nonblocking exclusive `flock(2)` on persistent `<git-common-dir>/bc-drain/write.lock`, then the v1 sibling for one line operation. Pin identity; never replace the lock or pass its descriptor. Replace and sync `write-status.json` beside it under lock. The current direct helper wrote through `final`; keep managed operation disabled pending coordinated upgrades and retest. With pinned progress only, the index check passed but a clean gate failed. Use the proved detached exact commit for checks only, comparing authoritative bytes, index and HEAD before and after. No proof means no delivery.

**Driver event map.** References are in `concepts/bc-ready-to-done/body/`: W = `source-work-items.md`, D = `SKILL.md`. Each target change below starts protected before mutation. Record old/new HEAD and result in the original manifest and advance expected tip under lock. Return to `safe` only with verified ownership, reconciled baseline and no check pending on this tip. A failure or unexplained difference stays protected for recovery.

| Event and evidence | Phase before → during → after; proof to reopen |
| --- | --- |
| Start and baseline (D:97–101 “starting commit and tree SHA”) | idle → safe after excluding outstanding work, recording run, branch, tip, manifest and next check-in. Isolated baseline, builders and reviews do not mutate target. |
| Claim or resume (W:37,49 “committed `git mv`”, “Held by:”) | safe → mutation → safe after claim, holder and index commit verified. Track remote claim separately. |
| Replan dispatch notes, approved revision, promotion or restored wait (W:66–71,138 “commit the approved plan revision locally”) | safe → mutation → safe per target commit after plan evidence, blockers, original claim, placement and index match. Isolated planning itself stays safe. |
| Review-only tick, split, deferral, park or hold (W:77,85,98,122–128 “deferring commit”) | safe → mutation → safe after verdict, step records, location and retained claim agree. These and the preceding bookkeeping commits are not landings. |
| Landing (D:213–217,244 “exact landed copy checks”, “a normal outcome”) | safe → landing → safe after reviewed hash, landed commit, HEAD and copy disposition. A recorded `keep:` with verified landing suffices. For an immediate check go directly to early or final. |
| Intervening saves, next landing or premature end (D:217 “last landed commit recorded in the manifest”) | safe stays safe; saves advance only expected tip. Verify every intervening commit and record new baseline; renew affected review/checks. Reconcile before early termination, never gate an unrecorded tip. |
| Early or final gate (D:217–221 “checked commit and tree SHA”) | landing or safe → early → safe only on recorded pass with work continuing. Final → closeout only on pass and original-set accounting; failed or stopped runs stay protected. |
| Repair after a failed final gate (D:219 “rerun the failed gate on the corrected tree”) | final → landing → final without reopening. Validate the fix, review independently, land and prove the copy, then rerun the gate. If the fix cannot land, stop protected. |
| Closeout and publication (W:146 “commit the closeout records”; D:221 “publication tip”) | final → closeout → publication or local release. Verify blockers, permitted records, index and clean checks on the new tip. Keep authorization, push result and any release preparation protected. |
| Replay with work left (D “continue on the replayed tip”) | safe → mutation → safe by `reopen` only after exact proof and no pending check. Reconcile saves first. For both paths follow the [replay conflict and abort rule](requirements.md#state-model). On both paths compute the unique merge base with the new target, verify every ordered pair through the recorded pre-closeout tip (including idle and safe saves), record pairs and compare reviewed diffs. Empty list only when the pre-closeout tip is already in target; verify HEAD equals target then. |
| Replay after rejected push (D “the old gate does not count”) | publication → final → closeout → publication, never safe. Replay in final with the same proof, excluding old closeout records. Gate the new tip afresh, then write and record fresh closeout commits (no pairs for old ones), check the publication tip and recheck authorization before retrying. |
| Claim release (W “after publication”; D “local closeout is complete”) | From publication, local closeout or safe without landings, verify tip and account for claims before release to idle. Leave unchanged claims from the latest verified replay target alone unless a recorded commit of this run added that same line. Refuse outstanding own or unexplained claims. Setup and next start still stop and identify any holder. |

**Wait evidence.** D:101 records “checkout and log paths, completion marker and result”; D:169 sends completion notification “to the driver”. The sampled manifest recorded a baseline attempt with marker and later result, and a builder launch with job ID and deadline, not a periodic heartbeat. A deadline alone is not a driver check-in. Record the actual watch window; `states()` kept a matching live wait safe but refused after missed check-in, lost job or manifest, or contradictory ownership. Neither PID nor age clears protection.

Spent: 31h 17m active, 370.9M tokens, $317.49 (estimated; pi 125 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
