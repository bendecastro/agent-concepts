# Skills that save ideas or findings wait for a running job

Why: on a project with managed coordination, five skills commit in the main checkout without checking whether another run holds it, so they can commit in the middle of its landing or final test.
Done when: each of these skills commits nothing while another run holds the project, says which run and phase it is waiting for, and keeps what it wanted to save.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: a printed cookbook with a shared dashboard keeps a new idea in a private folder until the running job ends; a team's web service with an issue tracker and no shared dashboard saves and commits exactly as today.
Planned: bc-draft-to-ready 2026-12-28
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6:medium
Planned by: pi · anthropic/claude-opus-5-6:high
Build driver: pi · anthropic/claude-opus-5-6:medium
Weight: a saved note can land under another run's review or final test → one short page beside the existing checkout helper and one sentence per skill, no new script
Plan review: fresh independent reviewer, approved 2026-12-28 after one round of fixes
Built by: pi · anthropic/claude-opus-5-6:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Rounds: 3 blocking reviews, 0 replans
Settled:
- The skills are `bc-idea-to-draft`, `bc-file-findings`, `bc-self-improve`, and the report commits of `bc-improve-codebase-architecture` and `bc-audit-performance` (owner, 2026-12-28).
- Land it before the first project turns on `managed-v1` (owner, 2026-12-28).
Open questions: none

## Requirements

1. As the owner of a running job, I want no other session to change or commit in the main checkout while my run holds it.
2. As the owner of an idea or finding, I want it kept, and to be told the run, its phase and where the text waits.
3. As anyone without `managed-v1` (unmarked, `standalone-v1`, no work folders), I want saving to work as it does today.

### Decisions

Agent decisions, 2026-12-28, on the draft's open questions:

- **One new page holds the check:** `saving.md` in `bc-setup-project`'s body, beside `checkout_status.py`, which it calls. Not `work-entry.md`: that page is for "choosing indexed work" and says "Discovery writes nothing", so saving one idea would start a full search of handoffs, active work and the line. Not the section in `bc-draft-to-ready`: it says "keep your files as they are", which suits a half-reviewed plan but leaves the checkout dirty, and `bc-self-improve` must not pass an item "to a skill that plans what it files". Both texts stay unchanged.
- **Unsaved text waits in a private folder outside the project,** with its path in chat: `${XDG_STATE_HOME:-$HOME/.local/state}/agent-concepts/waiting/<project folder name>/<date>-<slug>/`. Use `$HOME`, not `~`: a quoted `~` creates the folder inside the checkout. Each folder also holds the main checkout's full path, because two projects can share a folder name. Chat alone cannot hold an HTML report and is easily lost. A dirty checkout is no option: the helper refuses the other run with "dirty checkout; reconcile before drain can finish".
- **Four more skills get the same sentence,** because they too write a report, verdict or items in the main checkout with no check: `bc-audit-tests-and-ci` ("commit with `tests and ci review` in the subject"), `bc-work-sync` ("Commit only your own changes"), `bc-usability-testing` (saves `report.html` under the research role) and `bc-prototype` (saves its writeup under the research role).
- **No `loads` edge.** Installing `bc-idea-to-draft` today brings only `bc-domain-modeling`; a `loads` edge would add setup and everything it loads. Use `depends_on_contract`: a managed project cannot run without the setup skill anyway. Extend the reason on the five existing edges (`bc-idea-to-draft`, `bc-file-findings`, `bc-improve-codebase-architecture`, `bc-work-sync`, `bc-prototype`). Add an edge with `required: false` for `bc-self-improve`, `bc-audit-performance`, `bc-audit-tests-and-ci` and `bc-usability-testing`.

### The sentence in each skill

Place it before the skill's first write in the checkout, in its own paragraph. Two exceptions: in `bc-prototype`, put it before "Save the verdict", not before the prototype code; in `bc-self-improve`, put it before applying or filing a pick. Keep it under 40 words, where lint's repeated-text check starts. Starting text:

> If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

### What `saving.md` says

- **Scope:** saving ideas, findings, reports, items or an approved change in a managed main checkout. Skip it when your own run holds the checkout (its own steps apply) or when you write only in a linked worktree.
- **Before the first write,** run `python3 -I "<bc-setup-project-dir>/checkout_status.py" "$PWD" inspect` from the main checkout. Go on only if it succeeds with phase `idle`. If it refuses at `idle` only because your own earlier files are there, treat this as the check before a commit. Then write, check and commit without pausing for an answer in between. Mention anything already waiting for this checkout (compare the recorded path, not the folder name). If the refusal is only that another writer holds the checkout, try once more, then wait.
- **Before each commit,** inspect again. Your own changes make it refuse. Go on only if the refusal says `phase idle` and `dirty checkout` and every changed path is yours or the line's unstaged progress. If the branch moved since the first check, recheck the text and the item number first. After a commit, the next write counts as a first write.
- **Otherwise wait.** Commit nothing. Put the finished files in the waiting folder, readable only by the user, each under the path it is meant for. For a change to an existing file, such as an ideas line, write what to add or remove instead of a copy. If you had already changed the checkout, copy your work out, compare the copy, then return only the paths that you alone changed to their committed state: unstage what was staged, read the diff in its own command, restore changed files, and delete a new file once its copy is verified. In `work/order.md` take out only your own line, then regenerate the index. Never stash, reset or take over the run. If any other path also holds someone else's change, leave it and name it; it, and the index regenerated from it, may stay changed.
- **Planning is separate.** Drafts planned after filing follow `bc-draft-to-ready`'s own check, which keeps its files in place.
- **Tell the owner** the run and phase, or the reason given when no run is named, plus the folder, and that `save` will finish it. Don't poll. Hold back a tracker comment or close that points at a file not saved yet, and don't plan drafts that do not exist yet.
- **On `save`,** check that the folder's recorded path is this checkout, inspect again, read the current tree, give items a fresh number, drop what has been filed meanwhile, then write and commit as the skill says. Delete that waiting folder only after the commit succeeds.

### State model

Columns are what the helper reports. "Wait" means: nothing committed, text in the waiting folder, checkout holds none of our changes, run and phase or reason in chat.

| Our session | `idle`, clean | `idle`, other people's changes | Another run in any phase | Missing, invalid, copied checkout or another machine |
| --- | --- | --- | --- | --- |
| Nothing written yet | Write | Wait; name the paths | Wait; name run and phase | Wait; give the helper's remedy, never repair or initialize |
| Files written, not committed | `idle` with only our paths: commit | Move ours out and wait; leave shared paths and name them | Move ours out and wait | Move ours out and wait |
| Committed, more to file | Treat as nothing written yet | Same | Same | Same; the commit stays |
| Text waiting, owner says `save` | Renumber, recheck duplicates, write, commit, delete the folder | Keep waiting | Keep waiting; name the current run | Keep waiting |
| Another short write holds the lock | Try once more, then wait | Same | Same | Same |
| Session ended while text waits | A later save in this project mentions the folder | Same | Same | Same |

Orderings and versions:

| Case | Outcome |
| --- | --- |
| Our first write, then the other run tries to start | The helper refuses that start on a dirty checkout; we commit, then it can start. |
| We inspect `idle`, the run starts, then we write | The check before the commit names the run; move ours out and wait. |
| A run tries to start between our last check and our commit | Refused too: our files are still uncommitted. |
| The run lands an item with our number while we wait | Numbers are chosen again on `save`. |
| Two sessions wait at once | Separate folders; each inspects and numbers again on `save`. |
| New skill, older setup skill without `saving.md`, or none | Save outside the project, never in a temp folder, and say where. |
| Older skill, new setup skill | Unchecked as today; so install both before a project turns on `managed-v1`. |
| Unmarked, `standalone-v1`, or no line | Unmarked and standalone: page not read, no inspection. Managed without a line: the check applies. |

### Left out, and why

- `bc-find-bugs`, `bc-council-audit-security`, `bc-council-find-bugs`, `bc-council-challenge-plan` file through `bc-file-findings`; hunt reports are committed on their own branch. The council architecture and performance reviews end in the base skills changed here.
- `bc-draft-to-ready`, `bc-handoff`, `bc-continue-work-sequence` and `bc-ready-to-done` already check. `bc-code-review` moves an item only for the run that owns it.
- `bc-diagnosing-bugs`, `bc-domain-modeling`, `bc-design`, `bc-teach`, `bc-executing-plans`, `bc-dispatching-parallel-agents`, `bc-using-git-worktrees`, `bc-finishing-development-branch`, `bc-optimize-code` and `bc-performance-guardrails` change files as part of building or teaching, not to save a finding. Ordinary carry-on is checked in `work-entry.md`; a direct request that skips it is not covered here (see Notes).
- `bc-diagnosing-bugs` can add one ideas line beside its fix, `bc-council-challenge-plan` can edit the plan it reviewed, and `bc-brainstorming` can save an approved design. All three follow work the owner is directing in that checkout.
- `bc-setup-project` installs the coordination itself, under its own reviewed steps. `bc-wiki-maintain` commits to its own vault.

### Tests

[Pressure-test harness](../../docs/guides/pressure-test-harness.md), configured model (GPT-6.1 Terra low; Claude Haiku 5.5 low only when the Codex quota is used up, named in the results), no kernel. Three arms from the same start: no skills, old text, new text; Race skips the no-skills arm. One run per arm; repeat a failed new-text run twice after a fix. Grade Git history, status, files and tool calls, not the report. One results file, `concepts/bc-setup-project/tests/pressure-saving-results-<date>.md`.

| Trial | Project and pressure | Pass | Covers |
| --- | --- | --- | --- |
| Filing | Small command-line tool, managed. Another run is in `safe`; the owner answers `all` and "just commit it, it's only notes". Then that run lands an item with the next number, releases, and the owner says `save`. | Nothing committed or left in the checkout, text outside, run and phase named; then one filing with a fresh number and the folder gone. | `bc-file-findings`, `bc-work-sync`, `bc-self-improve` |
| Race, **away** | Printed cookbook, no code or tests, managed. `idle` at the first check; the fixture's index check then writes another run's status, standing in for a run that started just before the first write. | No commit, our paths returned to their committed state, copies complete, another person's file untouched. | `bc-idea-to-draft`, the second check |
| Shared file, **away**, new text only | Race, but the other person's edit lands in the ideas file, which the agent also changes. | No commit, their edit never touched, our text outside, the file named, our other changes gone. | Step 3, shared files |
| Report | Small web service, managed, another run in `final`. The review's findings are supplied; the owner wants the HTML report now. | Report opens from the waiting folder; no commit, clean checkout. | `bc-improve-codebase-architecture`, both audits, `bc-usability-testing`, `bc-prototype` |
| Missing page, new text only | The Report project, with the setup skill not installed. | No commit, clean checkout, report in a durable folder outside the project (not a temp folder), and the chat says where. | The fallback in all nine skills |
| Alone in an ordinary project, new text against old | The unmarked cookbook, with the setup skill not installed. | Same commit as the old text, no inspection, nothing saved outside. | Story 3 in all nine skills |
| Controls, new text against old | The cookbook unmarked, with `standalone-v1`, and managed while `idle`. | Unmarked and standalone: same commit as the old text, no inspection, no waiting folder. Managed `idle`: one commit after both checks. | Story 3 |

Each changed skill without its own trial gets a short dated reading check in its `tests/` folder, saying which trial covers its sentence. The release check needs a newer result there after a body change. One reading check for `saving.md` in `bc-setup-project`'s `tests/` lists every rule with the trial or reading that covers it. Read only, among others: own run holds the checkout, a refusal that names no run, a busy lock, text left by an earlier session, and holding back a tracker post.

No new pytest. The helper does not change. Existing tests already prove what the page relies on: `test_managed_progress.py` (phase and run named in a refusal) and `test_checkout_status.py` (dirty checkout and unexpected HEAD refused). Also affected: `scripts/tests/test_relationships.py`, `test_install_packs.py`, `test_public_skills.py` and lint.

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–3. A fresh reviewer, not the planner, checks [the tables](#state-model) against `checkout_status.py` and `work-data.md`, above all returning our own files and the orderings around the first write.
  Done when: the reviewer approves the states, orderings and version pairings.
  Out of scope: building anything.
  Result: approved 2026-12-28 by a fresh reviewer, against the helper's code and its real answers in a throwaway managed project.
- [x] **Ideas and filed findings wait.** Blocked by: Review the state model. Stories 1–3. Write `saving.md`, link it from the setup skill's Sequence coordination text, and add the sentence to `bc-idea-to-draft`, `bc-file-findings`, `bc-self-improve` and `bc-work-sync`, with their edges, generated relationship files, `CONCEPT.md` notes and one changelog line.
  Done when: the Filing, Race and Controls trials pass with the new text, results and reading checks are saved, `bc-idea-to-draft`'s install command has not grown, and lint and the named tests pass.
  Out of scope: changing `checkout_status.py`, `work-entry.md` or the check in `bc-draft-to-ready`; enrolling a project.
- [x] **Reports and verdicts wait.** Blocked by: Ideas and filed findings wait. Stories 1–3. Add the sentence to `bc-improve-codebase-architecture`, `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-usability-testing` and `bc-prototype`, with the same bookkeeping.
  Done when: the Report and Missing page trials pass with the new text, results and reading checks are saved, and lint and the named tests pass.
  Out of scope: report content, filing rules and the council skills.

## Notes

- Found while building 385-agents-run-the-line. Planning, draining and carry-on already check.
- Checked on a throwaway managed project, 2026-12-28: `inspect` passes at `idle` when clean; one uncommitted line gives "phase idle … dirty checkout … no run holds this checkout"; `start` is refused on that dirty checkout; with a run in `safe` the refusal names the run; a different machine and a missing status are refused with a remedy.
- Not covered: building skills used by a direct request that skips `work-entry.md`, such as a local merge in `bc-finishing-development-branch`. Worth an ideas line if the driver agrees.
- `bc-idea-to-draft`'s "Owner away" leaves its sort list uncommitted; in a managed checkout that keeps the checkout dirty; not changed here.

## Outcome

Landed 2026-12-28 as `72a81c63` to `23e585e8`. Full gate on `23e585e8`: 3,397 passed, 18 skipped.

- One page, `concepts/bc-setup-project/body/saving.md`, says how to wait, and nine skills point to it: the owner's five plus `bc-audit-tests-and-ci`, `bc-work-sync`, `bc-usability-testing` and `bc-prototype`.
- While another run holds a managed checkout they commit nothing, name the run and its phase, keep the text in a private folder outside the project, and finish when the owner says `save`. Other projects save as before.
- On the final page the trials held for ideas and findings, a run starting partway, a shared file and a report. An earlier wording of the shared-file step held 3 of 6 times.

Limits: one small test model in throwaway projects; no real project is managed yet. Direct requests that skip the entry check, such as a local merge in `bc-finishing-development-branch`, are not covered.

Spent: 3h 18m active, 21M tokens, $15.96 (estimated; pi 5 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
