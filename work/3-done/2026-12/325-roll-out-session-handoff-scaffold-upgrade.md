# Roll out the session-handoff scaffold upgrade to the owner's projects

Why: `bc-setup-project` only adds missing files and never rewrites an existing root `AGENTS.md`, so projects scaffolded before item 324 lack its "Session handoffs first" line and the `.bc-agent/.gitignore` that ignores `.bc-agent/handoffs/`. Ignoring stays safe through `bc-handoff`'s `.git/info/exclude` fallback, but a bare "continue" in those projects does not look for a waiting session handoff. Item 331 adds a second scaffold upgrade; doing both at once changes each project once.
Done when: in each of the eight projects, the check commands of the two migration sections named below show nothing left to do, each of the seven pieces is present or recorded in the Outcome as not applicable with its reason, and the change is committed there under that project's own publish rules; the Outcome lists each project by position with its commit. A held project is not done: name it and the reason, and leave this item open.
Stage: next
Blocked by: 331-record-plan-and-build-drivers
Kind: docs
Source: bc-draft-to-ready (owner grill 2026-12-22, Q10)
Settled:
- The owner, 2026-12-22 (Q10): the scaffold adds the pieces and prints upgrade notes; rolling it out to the owner's repositories is its own work item, coordinating with whichever sessions are live in each.
- The owner, 2026-12-24: "build 325".
- The owner, 2026-12-24: the eight projects with commits that week, not the four learning projects; and it waits for 331.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-6:low
Build driver: pi · anthropic/claude-opus-5-6:medium
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: "continue" finds a waiting handoff in the projects in use → two existing migrations applied by hand once per project. Rejected: an upgrade script (eight uses, and every root `AGENTS.md` differs), and all other migrations (report them, do not apply them).
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, second check, after a reviewer (GPT-6.3 Astra medium); all blocking findings closed

## Requirements

- **Which projects:** exactly the eight the owner chose on 2026-12-24. Their names, in alphabetical order, are in the private planning manifest of run `2026-12-24-plan-all-drafts`, § Projects for 325, on `omarchy`. Hold a project that is missing or has moved, and ask; never put another in its place.
- **What:** two sections of `concepts/bc-setup-project/body/MIGRATIONS.md`: "Session handoffs", and the one 331 adds for the driver lines. Follow each section's own check and steps, except: do not rerun setup in a project (it would also create gates, workflows and pages nobody asked for). Create `.bc-agent/.gitignore` by hand with the line `handoffs/`, and take the other texts from a fresh scaffold of the same archetype in a scratch folder.
- **Seven pieces** per project, because the two check commands see only the first three: (1) the `handoffs/` ignore line; (2) the **Session handoffs first** line in the root `AGENTS.md`; (3) the index script that reads the driver lines; (4) the "Carry on with active work first" rule with its handoff pointer; (5) the "Start non-trivial work" row with its handoff pointer; (6) the five-line attribution rule; (7) the attribution lines in the work-item template.
- **State seen on 2026-12-24:** all eight have a root `AGENTS.md`, none has `.bc-agent/.gitignore`, and none ignores `.bc-agent/handoffs/`.
- **Other machines:** every scaffolded project found that day on the owner’s two other machines is also on `omarchy`, so nothing is edited there. One of the eight has no git remote on `omarchy`, and its copies elsewhere were at an older commit. How they are updated is unknown: find out, and report it if they are not.

### State model

One project's checkout. Writers: this item, the project's own sessions, and an older or newer scaffold. Check each piece on its own (the line in the root `AGENTS.md`, the ignore file, and each piece 331's section names, such as the work-item template and the index script); one piece being there says nothing about the others.

| Pieces in the project | This item runs alone | Interrupted, then resumed | Another session changes the project meanwhile |
| --- | --- | --- | --- |
| None | Add all in one commit | Read the pieces again; finish from what is there | Agree files first; otherwise hold |
| Some | Add only the missing ones | Same | Same; keep the other session's text |
| All | Change nothing; record the commit that has them | Same | Same |
| A piece is there but locally changed | Merge, keeping the project's own rules | Same | Hold if the two texts disagree |
| The new index script rejects an attribution line of an old item, only for its form | Rewrite the line in the accepted form with the same harness, model and effort, and move any extra words to the item's Notes; then install | Same | Same |
| The new index script rejects an old item for a fact (unclear model, missing outcome) that the old script accepted | Do not install it; hold the project and name the item | Same | Same |
| The old text a step replaces or inserts beside is absent | Add the whole attribution rule where that project keeps its work-item rules, and all five attribution lines to an existing template. No template: create none and record that piece as not applicable | Same | Same as Some |
| Both scripts reject the same item | Install; the failure is not this change's | Same | Same |
| The project's index script differs from every published version | Merge the driver changes into it by hand and keep its own parts; run both scripts' checks and the project's own index-script tests on the result: the tests pass as they did before. Judge old items by the merged script: an error only the published one gives, because it lacks the project's own parts, is neither fixed nor a reason to hold | Same | Hold if its session is changing that script |
| Committed on a side branch, not on main | Bring it onto main, then check there | Find the commit from the Outcome; do not write it again | Hold; keep the branch |

## Steps

- [x] **Review the state model.** Blocked by: 331-record-plan-and-build-drivers (whole item). A fresh reviewer checks the table against 331's migration section as it landed. Done when: approved after any fixes. Out of scope: editing projects.
  Review: approved by bc-drain-reviewer 2026-12-24, second check
- [x] **Upgrade the eight projects.** Blocked by: Review the state model.
  - Per project: list live sessions and agree files with any session there; if it has uncommitted changes or a live drain, work in a worktree cut from its main branch, and hold the project if its session asks. Then apply the two sections, keep local changes to the rules, and run the project's work-index check and lint if it has them. Commit only these files, ask the publish check about the main checkout, and push only on a match whose conditions hold.
  - One fresh reviewer reads all eight diffs together before any of them reaches a main branch.
  - Work done in a worktree counts only once it is on the project's main branch and the checks pass there. If that would disturb local changes, keep the commit and hold the project.
  - Test to see fail first: record each section's check and the work-index result before the change; a missing piece is reported as missing.
  - Done when: after the change both checks report nothing to do in every project, each of the seven pieces is present or recorded as not applicable with its reason, `git check-ignore -q .bc-agent/handoffs/active/x` succeeds, and `python3 .bc-agent/scripts/work_index.py --check` exits 0 or fails only as it did before the change (compare both outputs).
  - Out of scope: other migrations a rerun of setup reports (list them in the Outcome), the learning projects, and writing driver lines into old items.
  Review: approved by bc-drain-reviewer 2026-12-24, all eight diffs together, no findings
  Gate: pass both section checks and the work-index check in all eight projects 2026-12-24 (position 8 fails on the same two old items as before)

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min each) | 2 | the table, then small, near-identical diffs | all eight projects | read each project's pieces |

Any slow check a project requires before a push runs once there; its time is unknown here.

## Notes

- State on 2026-12-24 at the start of the build: no project has any of the pieces. Seven have the published index script from 0.19.0, one has its own version of it. The new script rejects ten old items in three projects, all for the form of `Planned by:` (a harness written as a display name, a model written as a display name with the effort in brackets, or "corrected by" added to the line; three of the ten are in the project whose check takes 47 seconds); the table's rows for that are new. The published script also rejects five done items in the project with its own version, on review evidence; that project's version accepts them. In one more project both scripts reject the same two items.
- One project has a live drain landing commits; its part is prepared in a worktree and lands only when that drain agrees or has ended.

- Project names stay out of this public file; the Outcome gives positions in alphabetical order.
- The plan stays in work-drafts although it is complete: work-ready would let a drain take it, and a drain lands diffs only in its own repository.

## Outcome

All eight projects have both upgrades on their main branch; none is held.

| Position | Commit | Published |
| --- | --- | --- |
| 1 | `b724296` | pushed |
| 2 | `fa566c2` | no remote; the copies on two other machines get it with that project's next update, made directly between the machines |
| 3 | `d2de88e` | pushed, by the owner's answer 2026-12-24 |
| 4 | `7521560` | pushed |
| 5 | `117a3853ba` | pushed by that project's own session, unchanged, after its review and full gate |
| 6 | `274d8d7` | pushed, by the owner's answer 2026-12-24 |
| 7 | `fd4a7a9` | pushed, by the owner's answer 2026-12-24 |
| 8 | `2a29e2cf` | pushed, by the owner's answer 2026-12-24 |

- All seven pieces are present in seven projects. In position 2 the template lines do not apply: that project has no work-item template.
- Ten old `Planned by:` lines were rewritten in form only (five, two and three in positions 1, 2 and 5). Position 5 kept its own index-script parts; its 23 script tests pass as before.
- Position 8's index check still fails on two old items without an Outcome, with the same output as before the change.
- Other migrations a rerun of setup reports, not applied: closure rules and scripts and cross-project blockers (all but 6 and 7, which report only the blockers); an ignore line for reminders (1 to 5 and 8); a routing row for design and guardrails (1, 3, 4, 5, 8); stages (1, 2, 3, 8); Markdown links in the map (1, 3, 4).

Spent: 35m active, 4.3M tokens, $2.23 (estimated; pi 3 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
