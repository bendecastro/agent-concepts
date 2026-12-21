# Filing ends at drafts with evidence

Why: `bc-file-findings` files a review's findings and then plans every draft in the same reply. The owner decided on 2026-12-21 that findings should land as drafts and be planned in a later session: items filed at the end of a session are often small, can be merged with later ones, and planning each at once produces many small, fragile items. A draft should carry enough evidence to be kept, merged or dropped without planning or building it.
Done when: `bc-self-improve` files a picked proposal as a draft with its evidence and does not plan it, and nothing in its body sends a picked proposal to planning.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21, in the session that ran the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder)
Who else runs this: a Python package maintainer who reflects on a session and picks two proposals gets two committed drafts holding the session evidence, and nothing is planned; a documentation team with no work pipeline gets the drafts in its existing task file or listed in the reply
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: claude-code · claude-fable-5-2
Built by: claude-code · claude-fable-5-2
Reviewed by: claude-code · claude-opus-5-5:high
Weight: reflection items stop costing a planning pass before the owner has decided they are worth one → one paragraph rewritten in one skill and one edge removed, with a reading check
State model: none, instruction text only: filed drafts reuse the header lines the intake already defines and gain a prose section; no writer, transition or stored state changes
Plan review: none: scope narrowed by the owner to one paragraph and built in the same session, not handed off unattended; the wider plan was approved in round 3 (fix-verifier · claude-opus-5-5, 2026-12-21)
Rounds: 3 blocking reviews, 1 replans

## Requirements

Scope narrowed by the owner on 2026-12-21, after this item was planned for every caller of `bc-file-findings` and a build had started (stopped before any change): "but can we not make a distinction between self improve and the rest then? all of this is making things more complicated then they should. all i want is that self improve lands things as drafts instead of fully planned". The wider plan is in this file's history (commit 8ecdbf2f) and is not built. The owner also asked that the drafts be "rich of data" so they can be planned "in a completely different session in a distant future".

1. `concepts/bc-self-improve/body/SKILL.md` § Decisions record: a picked proposal that becomes later work is filed as a draft by this skill and not planned, promoted or started in the session. The skill uses the filing steps its fallback branch already had (numbered item in work-drafts from the main checkout, `--place`, regenerate, `--check`, commit), keeps the worktree and no-pipeline cases, and no longer loads `bc-file-findings`, whose rule is to plan every draft it files.
2. The draft holds its evidence itself: the incident quoted with times and sources, the commit and date observed, how often it happened and where it did not, what the proposal would and would not have prevented, what already covers part of it, a rough cost labelled as an estimate, and overlapping drafts; `not known` for a missing part; the report path only beside the facts.
3. `concepts/relationships.json`: the `bc-self-improve` to `bc-file-findings` `loads` edge is removed; views regenerated.
4. `bc-file-findings` and every other skill that files findings are unchanged.

Test: a reading check, because the rule is one fixed action at a named moment (stop after the filing commit), the removal of a step, and a list of what the draft holds; the owner accepted a reading check for this change on 2026-12-21. Not built: the 18-run pressure test of the wider plan.

## Steps

- [x] **The reflection skill files drafts with evidence and stops.** Blocked by: nothing.
  Done when: requirements 1 to 4 hold; the reading check, `CONCEPT.md` record, changelog line and log entry are written; lint reports 0 ERROR and the work index check passes.
  Out of scope: `bc-file-findings`, other callers, a release.
  Notes: Built 2026-12-21 by the driving session in the item's worktree after the wider build was stopped.
  Review: changes requested by reviewer at 8ecdbf2f..26477887 2026-12-21
  Review: approved by re-reviewer at 8ecdbf2f..26477887 2026-12-21
  Gate: pass scripts/gate at a2d76478 2026-12-21

## Evidence for a later keep, merge or drop decision (2026-12-21)

Note 2026-12-21: this section was written when the item was filed for every caller. The owner later narrowed the item to `bc-self-improve` only (see Requirements); the statements below about every caller, and the open points, describe the wider plan, which is not built.

**The owner's words:** "i don't think you should be planning the items straight away. some times the items are actually small things and if i wait long enough they could be merges with other stuff and we also end up getting a lot of small and fragile items this way. i think they should land as drafts and i then take them in another session in order to plan them out properly. i just need the agent that files them to leave as much evidence as it can so that we can be able to eventually even drop it without planning or building it". Asked whether the split should hold for every caller or only for reflection, the owner chose every caller.

**What happened in that session:**
- The reflection filed two picked proposals (items 315 and 316) and planned both at once, as `bc-file-findings` step 4 requires. Both independent plan checks came back with changes requested.
- Item 315's check showed its premise did not hold (the rule would not have prevented any of the three incidents cited), and the owner dropped it. Planning and checking it cost two agent runs that a draft with evidence would have saved.
- Earlier the same session triaged eleven open items, many filed at the end of sessions: one was dropped, one shelved and three closed as partial.

**A first attempt and why it was reverted:** `bc-self-improve` was edited to say "tell `bc-file-findings` that the owner reviews the drafts before planning". An independent review blocked it: `bc-file-findings` stops only when the user explicitly asks, lets a caller set only Kind, Source and contents, and says "the filing is finished only when every draft you filed has a `Planned:` line". Its step 4 says to plan "even when told ... 'file them and we're done'". The two bodies disagreed. A one-clause exception for callers was considered and rejected by the owner as a patch. The edit was reverted.

**What exists today:**
- `concepts/bc-file-findings/body/SKILL.md`: § With a project work pipeline, steps 1 to 4; step 4 is "Plan each filed item"; line 14 says to "file and plan in that same reply".
- That planning step was hardened on purpose: `concepts/bc-file-findings/tests/pressure-file-findings-results-2026-11-28.md` records a rewrite after two of three runs stopped before planning. This item reverses that behaviour, so its test must show the stop, not the planning.
- Callers found by search of concept bodies: `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-find-bugs`, `bc-improve-codebase-architecture`, `bc-prototype`, `bc-self-improve`, `bc-usability-testing`; `bc-draft-to-ready` also describes the handoff ("A skill that files drafts ... runs this command on them after its own filing has finished"), and its step 1 treats a `bc-file-findings` handoff as settled answers.
- `concepts/relationships.json` has a `bc-file-findings` to `bc-draft-to-ready` edge and each caller's `loads` edge with a reason that mentions planning.

**Evidence each draft should carry (proposed list):** the incident, with its times and the files or lines that show it; how often it happened and where it did not; what the proposal would and would not have prevented; any existing rule or check that already covers part of it; a rough cost to build and test; and any open draft it overlaps.

**Open points when filed (settled in Requirements above):** whether a caller whose owner does want planning straight away can still ask for it in the same message; what the tracker and no-pipeline branches do; whether `bc-self-improve`'s own fallback branch ("then plan it with `bc-draft-to-ready`") changes in the same item; how the existing pressure scenario is reused.

**Rough cost:** one section rewritten in `bc-file-findings`, small edits in up to ten caller bodies and `bc-draft-to-ready`, relationship reasons, and a paired pressure test with an away fixture.

**Overlaps:** none among open drafts (316-check-a-child-at-its-missed-estimate is unrelated).

## Outcome

`bc-self-improve` now files a picked proposal that becomes later work as a draft, with its evidence written into the draft, and does not plan, promote or start it. It does the filing itself and no longer loads `bc-file-findings`. Covered by a reading check; the first real reflection is the live check. Not released.

Not built: the wider plan this item first held (every skill that files findings stopping at drafts), set aside by the owner on 2026-12-21 as more than was wanted; `bc-file-findings` and its other callers still plan what they file, and that skill's description still lists reflection among the reviews it serves.

Spent: 24m active, 10.9M tokens, cost unknown (estimated; pi 0 sessions, claude-code 2 sessions without cost, codex 0 sessions; other tools not counted)
