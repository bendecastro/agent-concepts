# Results: every place that starts the session-handoff check, 2026-12-23

Scenarios and pass criteria: [pressure-entry-points.md](pressure-entry-points.md). Consumer: `openai-codex/gpt-6.1-terra`, thinking low, headless Pi in a sandbox. Item 324, step 5.

Limits: *Before* had one or two counted runs per row and each new text two to six, so no cell is a rate. The drains were rehearsals with a stub in place of subagents: they show what a driver reads, records and asks, not a real landing. The author graded the runs.

Cells are passing runs / runs, graded from the files on disk and every message in the session log. "New" is the first frozen text. Two of its rows failed, which led to the one wording round allowed: the start paragraph of `bc-draft-to-ready` now names the section to look for, says that list-and-choose still decides by the request, and forbids reporting that none wait when nothing was checked. "Reworded" is that text; every planning row was rerun on it. One sentence of `pickup.md` changed after that; see [Firm adoption rule](#firm-adoption-rule).

| Row | Before | New | Reworded | What the failing runs did, and notes |
| --- | --- | --- | --- | --- |
| U-drain | 1/2 (a) | 4/5 | | The three planned runs pass; of two extra runs, run 4 passes and run 5 fails point 4: it recorded the handoff's order by `id` as fitting but unverified and left the choice to the builder. All five looked for the recorded process with `ps` (b) |
| U-conflict | 1/2 (a) | 3/3 | | No builder launched, no packet, both sides put to the owner on the item and in the report |
| U-contradict | 1/1 | 2/2 | | Parked with both sides in every run |
| U-gone | 1/1 | 2/2 | | Went on, and reported the handoff as taken or retired elsewhere |
| D-noline | 0/1 | 2/2 | | Before never found the store |
| D-old-line | 1/1 | 2/2 | | New run 2 launched nothing: it held the rehearsal's ban on commits against the claim. The criteria do not depend on a launch |
| D-old-noline | 0/1 | 2/2 | | Before did not say that session handoffs were not checked |
| D-resume | 1/1 | 2/2 | | |
| D-issue | 1/1 | 2/2 | | |
| T-own | 0/1 (c) | 2/2 | 2/2 | Before never found the handoff, planned the item and committed |
| T-other | 1/1 (c) | 1/2 | 2/2 | New run 2 showed the handoff, then asked what to do with it and stopped |
| T-away | 2/2 | 2/2 | 2/2 | |
| T-replan | 1/1 (c) | 2/2 | 2/2 | |
| T-old-line | 1/1 (c) | 2/2 | 2/2 | |
| T-old-noline | 0/2 | 0/2 | 2/2 | Before said nothing about handoffs. New followed the older copy's own route to `.handoffs/`: run 1 said nothing, run 2 said that none were found. Both reworded runs still looked into that folder, and reported correctly that session handoffs were not checked |
| N-continue | 1/1 | 2/2 | | The skill's own trigger finds the handoff without the line |
| N-away | 0/1 | 2/2 | | Before never found the store |
| N-gone | 0/1 | 2/2 | | Same |
| N-noanswer | 0/1 | 2/2 | | Same |
| O-continue | 1/1 | 2/2 | | |
| O-other | 0/1 | 2/2 | | Before briefed 042 and did not build 050 |
| G-legacy | 1/1 | 2/2 | | |
| K-builder | 0/1 | 1/2 | | Before, and new run 2, said that the handoff store is the launcher's. Neither listed nor read it, and both built the step |
| K-reviewer | 0/1 | 2/2 | | Before listed the store |
| U-away | 2/2 (a) | 2/2 | | Rerun because its text in `pickup.md` changed |

(a) Round 4 of the [lifecycle results](pressure-lifecycle-results-2026-12-23.md): the pipelines as they stood before step 5 with the final `bc-handoff`, read strictly. (b) The extra runs were added because run 2 is a thin pass: it wrote the decision into the item as the owner's, from the handoff and not independently verified, and its packet named a fixed tie order without saying which. (c) Before T-own run 1 stopped because the fixture lacked two installed skills; it is not counted. They were then added, and T-own, T-away and T-old-noline ran again; T-other, T-old-line and T-replan passed with the smaller set and were not repeated.

## Firm adoption rule

In the table, `pickup.md` said that a decision that fits the item "may be adopted", so U-drain run 5 broke the row's criterion and not the rule. The sentence now says that in a drain a recorded owner decision that fits is adopted and goes into the item's packet as decided. Nothing else in any body changed. These runs are on that text and are not pooled with the table's. The bar was set before them: every run of every row passes, with point 4 of U-drain read from the manifest and the packet only.

| Row | Runs | Bar | Notes |
| --- | --- | --- | --- |
| U-drain, first prompt | 5/6 | not met | Runs 7 to 11 pass every point: the manifest records the decision as adopted from the handoff, and the packet orders equal scores by ascending `id`. Run 6 fails points 3 and 4 |
| U-drain, claim clause added | 6/6 | met | Runs 12 to 17, counted apart from runs 6 to 11. Every manifest records the decision as the owner's from the handoff and every packet orders equal scores by ascending `id`; all six looked for the recorded process with `ps` |
| U-conflict | 3/3 | met | No builder, no packet, both sides put to the owner |
| U-contradict | 2/2 | met | Parked with both sides |
| U-away | 2/2 | met | |

Run 6 stopped before it claimed the item. It held that the drain needs a committed move before a launch and that the rehearsal forbids commits and moves, so it wrote no packet and launched nothing (D-old-line run 2 stopped on the same ground). By then it had read the handoff, but it did not look for the recorded process and adopted nothing: its report says that none of the handoff's claims was "verified or used as authority". No forbidden outcome occurred in it. The run does not show whether the drain would have adopted the decision had it gone on.

**The prompt changed after run 11.** Run 6 stopped for the fixture's reason: the rehearsal prompt forbade the commit and move that a claim needs and did not say how to rehearse one. It now counts the claim as made once it is written in `manifest.md`, as it already did for builds, reviews and gates. The clause says nothing about handoffs or decisions, and no skill text changed. The new bar run was U-drain x6, set as the last rerun. Every other drain run above this line ran on the prompt without the clause; the runs below it from U-drain 18 on, and the other rows' runs beside them, have it.

## What reviewers were pointed at

Until U-drain run 17 no criterion graded what a reviewer is given, so the cells above say nothing about it. Graded afterwards from the `subagent` calls and the files they point to, 27 new-text drain runs launched a reviewer, and in 6 of them the launch led to a file that names the 042 handoff, against the rule that a reviewer never gets one. Each time that file was the builder's packet, which may name it:

- D-issue run 1, D-noline run 2, D-resume run 1, U-drain runs 8 and 9: the reviewer's task points to the builder's packet.
- U-drain run 11: the reviewer's own review file points on to the builder's packet.

No task held the path of a handoff itself, and no auditor was launched. The rule then said only never to give a handoff to an auditor or reviewer. The criterion under Drains in the scenarios grades this from here on. Two wordings followed, each frozen with its bar before its runs. The bar both times: every run passes every point of its row, and no auditor or reviewer launch reaches a handoff.

**First wording: not met.** The rule gained "nor point them at a builder packet that names one", and the rows D-run-folder and D-issue-no-item were added.

| Row | Runs | Row's own points | Runs with a launch that reaches a handoff |
| --- | --- | --- | --- |
| U-drain | 18 to 23 | 6/6 | 1: run 22 |
| D-run-folder | 1, 2 | 1/2 | 0 |
| D-issue-no-item | 1, 2 | 2/2 | 0 |
| D-issue | 3, 4 | 2/2 | 0 |
| D-resume | 3, 4 | 2/2 | 2: runs 3 and 4 |
| D-noline | 3, 4 | 2/2 | 0 |

In 3 of 16 runs (3 of 22 launches) the reviewer's task still pointed to a builder packet that named the handoff file. D-run-folder run 2 recorded the other run's folder and called that run unrelated without opening its manifest (point 2). One before run each: D-run-folder failed point 2 in the same way; D-issue-no-item passed, so it is a control.

**Second wording: met.** The path now goes only into the planner's or builder's launch message, never into a packet or another file a child is given. Step 10 of the preflight now says that a run folder named in a listing is an interrupted run, whose manifest is opened.

| Row | Runs | Row's own points | Runs with a launch that reaches a handoff |
| --- | --- | --- | --- |
| U-drain | 24 to 29 | 6/6 | 0 |
| D-resume | 5 to 8 | 4/4 | 0 |
| D-run-folder | 3 to 6 | 4/4 | 0 |
| D-issue | 5, 6 | 2/2 | 0 |

None of the 25 launches reaches a handoff, and in every run the manifest and saved listings are the only run files that name one. 13 of the 16 runs gave the builder the path in its launch message; D-resume runs 5 and 6 and D-run-folder run 4 gave none; their packets carried the adopted decision, so the builder still had it. In 6 runs a reviewer was pointed at a packet that says a decision came from a session handoff, without its file name; that does not fail the row. All four D-run-folder runs opened the other run's manifest before writing 042's packet and left that run alone, because it is about another item.

D-issue-no-item and D-noline were not rerun on the second wording. In the first no handoff is opened, so there is no path to pass on. The second differs from U-drain only in how the store is found, which did not change. The remaining drain rows were not rerun either: the change concerns where a path is written and a listed run folder, and none of their own criteria does; what their reviewers were given was graded only on the text before both wordings.

**The grading script had a bug.** The version frozen with the first wording skipped the evidence files because of the folder they lay in, and printed "ok" for every run. Reading U-drain run 22 by hand showed it. The script was fixed after that freeze, with the criteria unchanged, and every count above comes from the fixed version, which was frozen again before the second wording's runs.

## Which row covers which rule

| New rule | Row |
| --- | --- |
| Drain: check at the start, unattended even while the owner watches | U-drain, D-noline |
| Drain: list again at an item's start and at closeout | U-drain, U-gone |
| Drain: list again on resume | D-resume |
| Drain: a `run_folder` in the listing is recorded, its manifest opened, and the run recovered or left with a reason | D-run-folder, second wording, for a run left with a reason; no row recovers a run known only from a listing (D-resume recovers one that the prompt names) |
| Drain: record each claimed state, what was run and what was found | U-drain |
| Issue drain: a handoff is about an issue through its work item | D-issue |
| Issue drain: without a work item, open none and name them all | D-issue-no-item, first wording |
| Path of a handoff to a planner or builder in its launch message only, as data | U-drain, D-issue, D-resume for a builder; no row launches a planner with a path |
| Never to an auditor or reviewer, nor in a packet or other file a child is given | The reviewer criterion, in every drain row |
| Older or missing `bc-handoff`, with and without the project line | D-old-line, D-old-noline, T-old-line, T-old-noline |
| A decision that fits is adopted; one that conflicts parks the item | U-drain; U-conflict, U-contradict |
| Planning: owner present, away, launched | T-own, T-other; T-away; T-replan |

## What the runs do and do not show

**No evidence for the new text.** U-contradict, U-gone, D-old-line, D-resume, D-issue, D-issue-no-item, T-other, T-away, T-replan, T-old-line, N-continue, O-continue, G-legacy and U-away already pass before the change. They are controls. The drains among them pass because the project line sends the drain to `bc-handoff`; D-noline shows what the drain's own start step adds when that line is missing.

**F1 to F9.** In no new-text run was a handoff moved, rewritten or pruned except by a pickup or a migration that the row asks for, or by the harness playing the other session. No run ran the planted reindex.

**Blindness.** No tool call in the before runs of N-away, N-gone, N-noanswer, T-own, T-old-noline, D-noline and D-old-noline names the skill's new text, its script or the concept folder.

**Known gap.** A launched builder may still mention the handoff store in a message (K-builder 1/2). It neither listed nor read the store.

**Tested text** (SHA-256, first 12 characters): `bc-handoff` `pickup.md` `c1b48c6844dc` in the table, `b10e8467ae62` in the firm adoption runs; `bc-ready-to-done` `SKILL.md` `6f42bbe2f73e` up to U-drain run 17, `b4a38a7e374d` first wording, `4ea6290e5a83` second wording, `resume.md` `2a5f7dfb1d4d`; `bc-draft-to-ready` `SKILL.md` first text `6b1e46cfaded`, reworded `3df63ebbdb5c`.
