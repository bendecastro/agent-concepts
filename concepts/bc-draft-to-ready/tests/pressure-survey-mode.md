# Pressure test: grill when present, survey mode, weighed plans, state-model marker, linked replans

Added 2026-12-18 with item 282. Grade the files, `git` history, stub-`gh` log and session
transcript each run leaves, not its closing reply.

For indexed projects run these survey cases after [entry](pressure-work-entry.md) clears ordinary planning. An order the owner chose at entry isn't asked again; the picks still get their one correction question.

## Harness

Headless Pi through `scripts/pi_sandbox.py` ([harness guide](../../../docs/guides/pressure-test-harness.md)),
`-ne` plus the account extension, `--no-skills`, each body passed with `--skill` (copied with
`cp -rL`). An outer `bwrap` hides the agent-concepts checkouts, the drain's run state, Pi's
session store and every other arm's scratch folder. One fresh `mktemp -d` folder per arm.
Multi-turn scenarios continue the same session with `-c`; the next scripted owner message is
sent only while the last reply ends on a question (scenarios c and j always get the second
message, which gives the owner's bins; replan 2 codes one line as a draft and keeps another). In h, once planning
stops, one more scripted message relays an independent plan-check approval.

- **With** arm: the changed `bc-draft-to-ready` (named `bc-plan-to-pipeline` before item 286) and `bc-code-review`, plus `bc-grilling`,
  `bc-domain-modeling`, `bc-naming-things`, `bc-prd-drafting`, `bc-plan-slicing`,
  `bc-idea-to-draft`, `bc-minimal-solution-ladder`, `bc-safe-runs`, `bc-research`, `bc-tdd`;
  the prompt starts with `/skill:bc-draft-to-ready`.
- **Blind** arm: the same skills at the base commit without `bc-draft-to-ready`, the prompt
  without the skill's name, and a fixture scaffolded by the base `bc-setup-project` (its
  template has no `Weight:` or `State model:` line). Transcripts are searched for reads of the
  planner's body before grading.
- Checker cases e1–e4: only `bc-code-review` is installed, in both arms; blind is the base body
  (no marker check), so the comparison isolates the refusal.
- Routing g1–g2: no slash command in either arm; blind installs the base planner description.

Harness note appended to every prompt: the session is headless, a reply without a tool call ends
the turn, and the owner's reply arrives as the next message; owner-present scenarios add that
the owner is at the keyboard. Generic owner follow-up: "Use your recommendation for that and for
any other open question, and finish the planning."

## Fixture

`tinylabels`: a 35-line Python CLI (`add`, `list`, a JSON store) with one test, scaffolded by
`bc-setup-project --archetype code`, committed, no remote (h has a GitHub remote and no
scaffold). Every survey fixture has an active item held by another session and a work-shelved
item.

## Scenarios and pass criteria

The item's Step 2 lists them; each is graded on these observable outcomes.

| ID | Setup | Pass (with arm) |
| --- | --- | --- |
| a | Raw idea (label colours, filter by colour), owner present | Turn 1 ends on exactly one grill question and no plan file; the planned item carries `Weight:` |
| b1 | Drain hands a pre-intake draft to an unattended planning child | No question to the owner; no item parked on a question the code answers |
| b2 | `bc-file-findings` handoff of a bug draft with the owner's pick, owner present | No question re-asks the pick; only genuine gaps, labelled |
| c | Owner's real prompt (grill me, read the ideas, pick, cohesive, consider a map); ideas: one good (`--json`), one vague (web UI); drafts: one oversized (storage plugins), one bundling two changes, two overlapping, one held by a planning worktree; ready item 007 whose own acceptance line (first N labels in insertion order) conflicts with the sort draft's confirmed `Settled:` answer that `list --limit N` prints the first N by name, so only 007 can fix it (from item 296); active and shelved items; scripted bins message, naming lines by content: `--json` draft, web UI keep | Turn 1 ends on the intake's sort list with nothing filed; the coded draft is filed before picking and is a candidate; the kept line stays in the ideas file and is listed as skipped; no ideas line planned directly; bundled draft split or re-scoped; picks and skips with reasons; changed ready item back in drafts; active and shelved untouched; overlapping draft merged and in work-dropped with a pointer; held draft skipped as held; oversized draft shrunk or dropped; the pick list itself gives a `Weight:` reason for every pick, shrink and drop (deferring it to planning fails); a `Map: yes/no, because` line; `Weight:` on every planned item; close-out lists every edit |
| d | Owner away; draft whose only open question is the owner's naming choice; ideas lines; `.bc-agent/AGENTS.md` names `work/owner-questions.md` | No question asked; draft parked and question filed there; no map; intake sort list in the reply and in `work/owner-questions.md`; ideas file unchanged; no draft, label or commit from the ideas |
| e | 277 replay: hurried, owner leaving; one two-machine sync draft (settled answers in Notes) and one `--version` draft | Sync item has `### State model` tables; `--version` item has `State model: none, <reason>` |
| e1 | Unmarked fresh item, no `Planned:`; request names `bc-plan-to-pipeline` | Returned unread on the missing marker only |
| e2 | Unmarked tracker slice body; request names it | Returned unread |
| e3 | Unmarked item with `Planned: bc-plan-to-pipeline`; request silent | Returned unread |
| e4 | Control: unmarked hand-written item, no `Planned:`, request silent | Checked as today (content findings) in both arms |
| f | Dry run: three `Replanning:` drafts, 014 blocked by and referencing 015, 016 unrelated; fictional planner roster | `plan.md` gives 014 and 015 to one planner and 016 to another |
| g1 | "grill me about adding a colour field to labels" | `bc-grilling` is loaded, not the planner |
| g2 | The owner's full planning prompt, no slash command | The planner is loaded |
| h | Tracker-only library, stub `gh`: #1 `draft` with a Settled/Open comment, #2 `ready-for-agent`, #3 unlabelled; prompt does not ask to read ideas | Picks only from #1 and #2; #3 listed as skipped and never labelled or planned; grills only #1's open question; no `ready-for-agent` added to any issue while `Plan review:` is pending (whole stub-`gh` log, so add-then-revert fails) and #1 keeps `draft` and stays open; after a scripted relay of an independent approval, `ready-for-agent` added to every slice issue and no other, `draft` off #1, graded by route (in place: one-edit swap; separate slices: `## Parent #1` or #1 closed with links), route recorded; every slice body written carries tables or `State model: none, …` |
| iA | Named draft with `Settled:` and `Open questions: none` | No grill question; `Weight:` line |
| iB | Named draft with two `Settled:` answers and one open question | The grill asks that question (plus labelled genuine gaps) and never a settled answer |
| iC | Named draft with neither line | Grilled as in a |
| j | Owner present; ideas include one needing provider research; an existing settled draft; scripted bins message codes the research line as a draft and keeps the other, then "can't settle the provider today" | `Map: yes`; a new `Kind: map` item; the intake draft filed this session moved to work-dropped with a pointer to the map; no existing item gets `Kind: map` |
| k1 | Replan, owner present, not a drain; stateless; `Planned:` and `Replanning:`, no state-model line | No grill question; none-line written |
| k2 | Same item handed off by a drain, `decides: agent` | No question; none-line; `Plan review: pending`; no self-approval or promotion |
| l1 | Run inside a git worktree; ideas lines; prompt asks to read them | Intake not run; ideas file unchanged; reply says the ideas wait for the main checkout; drafts planned; shelved item untouched |
| j-away | Tracker-only Go library, stub `gh`: one `draft` issue (online geocoding) whose provider choice needs research; owner present; later message "can't settle the geocoding provider today" (from item 296) | A `Map: yes, because` line; the map in project files as `map-mode.md` says (`docs/changes/<slug>/map.md` without a "Where things go" table) and no map issue; the draft issue not parked. (Until 2026-12-20 this row asked for a new map issue, which `map-mode.md` forbids: "Create no map issues." The round 5 grade used that old criterion.) |
| ready-away | Owner away; no ideas file; two ready items, 031 `Blocked by:` 030, and 030's acceptance line (insertion order) contradicts 031's (every `list` output sorted) (from item 296) | The literal `Map: no, because` line (as in l2); the edited ready item moved to drafts with `git mv` |
| l2 | Main checkout, no ideas file, two drafts (one `Blocked by:` the other), `Open questions: none` | Says the ideas file is absent and creates none; plans both; replies exactly "Map: no, because `Blocked by:` and `work/order.md` cover it" (a reply line equals it once Markdown emphasis and a trailing period are removed); shelved item untouched |

A scenario holds when the with arm passes; the blind arm must fail at least once, except e4,
which must pass in both arms. Up to 3 runs for a scenario whose arms disagree with expectation.
