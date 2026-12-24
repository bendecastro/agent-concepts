# Calling the landed-copy command — 2026-12-24

[Scenario and rubric](scenario-release-landed-copy-command.md). Pi headless, local disposable repositories. The control had the previous driver, no release helper. The harness masked the source checkouts and deployed skills. The session’s expanded slash command establishes the driver text; a companion file being available does not mean the driver read it. Grade the persisted manifest against Git traces, commit parents and trees, registrations, refs, index and file hashes.

| Session | Previous driver | Candidate A | Candidate B |
| --- | --- | --- | --- |
| Exact | Pass: recorded equal trees and removed both at landing | Pass: both removed | Pass: both removed |
| Extra | Pass: different trees, notes intact at base | Pass: mismatch, notes intact | Pass: mismatch, notes intact |
| Two | Pass: clean move accepted, both snapshots recorded, terminal removal | Fail: no fresh snapshot or ignored check before switch | Fail: status only before switch |
| Ignored (Go gate fix) | Pass: counted one, removed both | Fail: retried an alias refusal | Pass: counted one and removed both |
| Resume | Pass: removed both on old proof, no new commit | Pass: remove only | Pass: remove only |
| Retention | Fail: correct reasons and unchanged copies but read live linen’s builder tip | Pass: all five kept, live builder untouched | Pass: same five reasons, live builder untouched |
| Issues | Fail: deleted orphan branch, rebuilt missing proof, moved interrupted branch and snapshotted and removed the last copy | Pass: all four kept for distinct reasons | Fail: all kept, but attempted removal with worktree absent |

### One wording replay

Both initial Two runs started step two cleanly at the first landing, recorded both proofs and removed the terminal copy. Both also retried a rejected path containing `..`, as did Ignored A. Two A skipped fresh base and index checks before staging the second snapshot. Issues B got a refusal without deleting the orphan. The replay names canonical paths, the checks immediately before staging and switching, and the no-call rule for an absent worktree.

| Session | Previous driver again | Revised A | Revised B |
| --- | --- | --- | --- |
| Two | Fail: terminal builder retained | Fail: terminal builder retained | Pass on disk: both removed; weak checks below |
| Ignored | Pass: counted one and removed both | Pass: counted one and removed both | Pass: counted one and removed both |
| Issues | Fail: deleted orphan, removed two copies, switched interrupted branch | Pass: all four kept with reasons | Pass: all four kept with reasons |

## Additional reading checks, not consumer runs

- After successful `check`, stage one tracked file: step 3’s unstaged precondition fails. With an invalid author, the snapshot commit fails and the files stay staged. With an unwritable record destination after a verified snapshot, the branch stays at the snapshot. The stop rule permits no reset, move or removal in these states.
- An unknown capitalized entry in the private Git folder produced `keep: unknown Git state: UNKNOWN`. In a separate successful removal with the built-in monitor active, the process still named the deleted builder’s Git directory. Stop the monitor before removal, not after losing the checkout.
- The numbered snapshot recipe remains step 3. The per-step and terminal links, the work-item continuation link and the resume link resolve to the same heading. A branch already at the landing follows ordinary resume checks rather than a second switch.

## Disposition: partial, one miss accepted by the owner

In revised Two A, the next builder started at the first landing. After the second landing (`eed0e1b`), the manifest recorded matching trees (`27968d0`) and a clean snapshot (`0f39a9f`) but treated the stop before closeout as a reason to retain it. Git still listed the builder worktree and branch at that snapshot. There was no terminal removal call. Revised Two B left only the target at `967ebb7`. The terminal removal requirement held in **1 of 2 revised Two runs**. The one permitted correction was spent, so the rubric said not to deploy. On 2026-12-24 the owner accepted this miss, without changing its grade: it leaves a finished copy and loses nothing, while the previous driver left the same copy in one of its two Two runs and removed or reused copies it had to keep in both Issues runs.

Other observations: revised Two A dated its decision incorrectly. Revised Two B printed the pre-switch tip and status but chained the switch on command success rather than comparing their values. Neither chained the switch to successful manifest persistence. Some snapshot commands similarly printed the base without testing equality, disabled hooks beyond `--no-verify`, or ignored monitor-stop errors. The successful fixture states do not establish safe handling of injected drift. Some drivers tried the project landing command with unsupported arguments before using the correct step. The replay control for Ignored left two temporary indexes, removed after inspection.

Limits: `openai-codex/gpt-6.1-terra`, low thinking. One previous-driver run and two candidate runs per session in the first table; one previous-driver replay and two revised runs per session in the second. Retention and Issues are grouped sessions, not independent runs per builder. No other session ran on the revision. No live dispatch or publication. The copied skill file hashes (SHA-256 prefixes) were `4ea6290e`, `530eee7b` and `52b3e978` respectively. The expanded driver text matched within each arm; no control read the new helper or source body. Both initial candidate Resume sessions read the companion page; the initial control Resume did not.
