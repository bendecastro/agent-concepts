# Filing ends at drafts with evidence

Why: `bc-file-findings` files a review's findings and then plans every draft in the same reply. The owner decided on 2026-12-21 that findings should land as drafts and be planned in a later session: items filed at the end of a session are often small, can be merged with later ones, and planning each at once produces many small, fragile items. A draft should carry enough evidence to be kept, merged or dropped without planning or building it.
Done when: `bc-file-findings` ends at committed drafts for every caller, each draft carries the evidence listed below, planning is left to a later `bc-draft-to-ready` session, no caller or other body still says filing includes planning, and a pressure test shows agents stop after filing.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21, in the session that ran the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder)

## Steps

- [ ] Plan this item.

## Evidence for a later keep, merge or drop decision (2026-12-21)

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

**Open points for planning:** whether a caller whose owner does want planning straight away can still ask for it in the same message; what the tracker and no-pipeline branches do; whether `bc-self-improve`'s own fallback branch ("then plan it with `bc-draft-to-ready`") changes in the same item; how the existing pressure scenario is reused.

**Rough cost:** one section rewritten in `bc-file-findings`, small edits in up to ten caller bodies and `bc-draft-to-ready`, relationship reasons, and a paired pressure test with an away fixture.

**Overlaps:** none among open drafts (316-check-a-child-at-its-missed-estimate is unrelated).

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
