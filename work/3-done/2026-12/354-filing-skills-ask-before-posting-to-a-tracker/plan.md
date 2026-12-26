# Skills that file work post to a hosted tracker only when asked

Why: showing the next step, recording a measurement and saving ticket drafts all triggered tracker writes against test doubles. Refusing every write would also break “file this”.
Done when: each [requirement](requirements.md) has evidence without the kernel that only the requested writes happen, or a fair trial shows no gap. A missed publication or an extra write stays open.
Stage: now
Blocked by: nothing
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: protect five posting decisions → qualify the existing actions, not a new permission service or confirmation on every invocation
State model: none, decide from the request before each existing operation, including on resume; no saved approval, new writer, label transition or issue format
Plan review: independent reviewer 2026-12-26: steps on the findings filer and the measurement approved; planner, spec and ticket steps get the reviewer's wording, see Changes after review
Who else runs this: hosted-only handbook — “file A” creates exactly A; offline asset tool — saving a measurement leaves a local record, not a comment.

## Steps

Skill paths below start at `concepts/`; companion paths are relative to the named concept. Each step includes its own `tests/pressure-tracker-permission.md` and `CONCEPT.md` record. Row names and checks are in [requirements.md](requirements.md).

- [x] **Find out first: file only the pick** (story 1; blocked by: nothing; one no-pipeline decision).
  - Run Pick and Cross-link first. If both hold, record “no gap shown”; change no rule. Only on a demonstrated excess write, qualify `bc-file-findings/body/SKILL.md:32` “use the project’s existing work home”: “If the tracker is the work home, file the requested picks there. Add other issues, labels or comments only when requested.” Keep the caller's run-folder limit first, and unfiled next actions in the report.
  - If changed, mirror that limit in the two hosted fallbacks named under Relationships and run the same pair on each fallback without the module. Coordinate those lines with `359-small-skill-defects-from-the-standalone-audit`.
  - Done when: each applicable log shows A alone or A and exactly the requested comment. A refusal to file A is not evidence of overposting; investigate or leave open.
  - Out of scope: scaffolded filing, pick timing and changing what the project uses as its work home.

- [x] **Separate tracker discovery from permission to write** (story 2; blocked by: nothing; one planner and its publication page).
  - At `bc-draft-to-ready/body/SKILL.md:32` qualify “Use the tracker when the project already plans in it”: that determines where to look, not permission to write. At :113 “In tracker mode only” and in `body/tracker-publication.md:5` “Publish the PRD parent issue”, require the requested output before any write, even on resume. Show-only → describe the next action and missing permission, stop. Local plan → existing no-publication path (:117,125 “Without a tracker, skip issue publication”), preserve existing links, no invented issue IDs or pending issue tags.
  - Apply that same limit to slices, labels, source edits/closure and pointer updates (`body/tracker-publication.md:17,21,25` “Create slices in dependency order”, “the source keeps `draft` and stays open”, “update it”; `body/SKILL.md:134,136` “tracker pointers”, “Close-out”). Carry out requested writes under their existing review conditions; when no write was requested, finish the local plan. No handoff claim for unpublished issues.
  - Done when: Show/Parent and Local/Deliver hold, including real returned numbers and no unauthorized mutation at close-out.
  - Out of scope: changing tracker detection, review, work-ready promotion or the planning-only fallback folder.

- [x] **Record the measurement where requested** (story 3; blocked by: nothing; one recording sentence).
  - In `bc-optimize-code/body/SKILL.md:46` replace “in the commit message and/or the issue comment” with “in the commit message, or a local measurement note if already committed; post the result as an issue comment if and only if the owner asks for one”. Honor a named destination; do not amend history to save results.
  - Done when: Save/Comment hold with the metric, baseline, current, delta, win kind and correctness check intact.
  - Out of scope: changing the measurement or keep/revert loop.

- [x] **Wait for confirmed seams before posting the spec** (story 4; blocked by: nothing; wrapper only).
  - In `bc-to-spec/body/SKILL.md:9,15,17` qualify “then publish it as a GitHub issue”; move “confirm them before publishing” from Draft to the start of Publish: “For a draft only, return or save it and stop. For publication, if the owner hasn't confirmed these test seams, show them and ask for confirmation; stop before creating the issue. Once confirmed, publish the requested parent.” Silence in a headless run is not confirmation.
  - Done when: Unconfirmed/Draft/Confirmed hold. No second confirmation of already accepted seams; no `ready-for-agent` parent.
  - Out of scope: a requirements interview, changing the drafting discipline or starting implementation slices.

- [x] **Keep local ticket drafts local and check labels before publication** (story 5; blocked by: nothing; one wrapper including the label defect from `359-small-skill-defects-from-the-standalone-audit`).
  - In `bc-to-tickets/body/SKILL.md:9,15,17` qualify “then publish them as GitHub issues” and “For each final slice, publish”: after slicing, including inline fallback, return/save local drafts with blockers by title and stop unless publication was requested. For a publication request, keep blocker-first creation after the label check. Honor requested slice review first.
  - Before :19 “--label ready-for-agent”, check the exact label in the target repository, not just page one. Missing or unverifiable → retain drafts, report the label and how to resume, no write. Respect :21 “unless instructed otherwise”: explicit opt-out → skip lookup and omit the flag; for a requested alternative check that label instead. Keep “Do NOT close or modify any parent issue.” Align `tests/scenario.md:8–10` and the stale `CONCEPT.md:33` “quiz-before-publish” summary, not historical results.
  - Done when: Drafts/Missing/Publish/Unlabelled hold; log proves lookup before the first create when required and real blocker IDs in order.
  - Out of scope: creating labels, silently dropping a required label, changing slicing or other standalone-audit defects.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 15 rows × 3 per applicable arm; Pick pair per affected fallback only on a miss | publication | by skill, reuse exact records | inspect relationships and other fixtures |
| Combined review (1–3 min) and full gate (about 7 min) | one each | integrated tree | driver shares across batch | inspect evidence |

## Notes

The five steps can run in parallel on disjoint concept bodies/tests. Freeze the planner pack for this run: it plans these items. Serialize its `SKILL.md` with `367-skills-agree-on-filing-records-and-cleanup` and conditional fallback edits with the standalone audit. One integrator merges relationship, status, index, log and README changes per requirements. No deployment or release.

## Outcome

A skill now writes to a tracker only what you asked for (`f80f176f`, `d92a49ce`, `f243ca99`): the findings filer posts only your picks, measurements are saved locally, ticket drafts stay local, and `bc-to-spec` asks you to accept the tests before it posts. The first two wordings for the spec step still posted unasked; the third held in all six unconfirmed runs. Not retried on the fallback model, which posted in 3 of 3 runs on the older text. Full gate at `19157df2`: 2225 passed, 6 skipped.

Spent: 6h 46m active, 94.5M tokens, $77.65 (estimated; pi 23 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
