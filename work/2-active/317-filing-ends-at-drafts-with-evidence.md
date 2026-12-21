# Filing ends at drafts with evidence

Why: `bc-file-findings` files a review's findings and then plans every draft in the same reply. The owner decided on 2026-12-21 that findings should land as drafts and be planned in a later session: items filed at the end of a session are often small, can be merged with later ones, and planning each at once produces many small, fragile items. A draft should carry enough evidence to be kept, merged or dropped without planning or building it.
Done when: `bc-file-findings` ends at committed drafts for every caller, each draft carries the evidence listed below, planning is left to a later `bc-draft-to-ready` session, no caller or other body still says filing includes planning, and a pressure test shows agents stop after filing.
Stage: next
Held by: claude-code work-items-scope-review since 2026-12-21 05:58 UTC
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21, in the session that ran the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder)
Who else runs this: a Python package maintainer after a bug hunt answers "all" and gets committed drafts with each bug's evidence and a named next action, and nothing is planned or started; a documentation team that keeps tasks in one shared file (no work pipeline) gets the same drafts in that file, as today; a user of either who writes "file them and plan them now" still gets planning in the same session
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: claude-code · claude-fable-5-2
Weight: every finding filed by ten skills stops costing a planning pass before the owner has decided it is worth one → one section of `bc-file-findings` rewritten (a step removed, an evidence list added), the lines in other bodies that promise planning corrected, and one pressure test, because the change reverses a behaviour that was hardened under pressure
State model: none, instruction text only: filed drafts reuse the header lines the intake already defines and gain a prose section; no writer, transition or stored state changes
Plan review: fix-verifier · claude-opus-5-5, approve 2026-12-21 (round 3, after a full check and a full recheck)
Rounds: 2 blocking reviews, 0 replans

## Requirements

The owner asked on 2026-12-21, after this item was filed, for it to be built at once ("build the reflection skill, i need that change straight away. no need to release"). Agent judgment, 2026-12-21: that means this item, because `bc-self-improve` files through `bc-file-findings`, so what a reflection does after filing can only change there; a reflection-only clause was tried and rejected the same day (see the evidence section).

### Behaviour

1. **`concepts/bc-file-findings/body/SKILL.md` ends at filing.** With a project work pipeline the skill does three steps: give every finding one home, place and check, commit the filing. Its step 4 ("Plan each filed item") is removed, with "the filing is finished only when every draft you filed has a `Planned:` line", "file and plan in that same reply" and the stop-only-when-the-user-asks condition (lines 14, 18 and 28 today). The filing is finished when the drafts are committed and the reply names the next action: planning in a later session with `bc-draft-to-ready`. In the no-pipeline branch, "use the project's planner if useful" becomes a next action named in the draft, not something done in the same reply. State the why once: findings filed at the end of a session are often small; as drafts they can be merged with later ones or dropped, where planning each at once produced many small, fragile items.
2. **Planning in the same session only on the user's own words.** When the user's own message asks for planning as well ("file them and plan them", "plan them now"), the skill runs `bc-draft-to-ready` from a settled source on each filed draft after the filing commit. A calling skill cannot ask for this. Nothing is ever started or built from this skill; that sentence stays with its excuses ("it's one line, just start it"). Agent choice, 2026-12-21, on the plan check's recommendation and the owner's standing instruction that day to take the recommended option on questions that hold work back: the owner's chosen option said "planning is always a later session"; this keeps one exception, because the owner's stated problem is agents planning before the owner has decided an item is worth it, which an explicit request in the same message does not raise, and a public skill should not refuse a direct request. Reported to the owner; removing the exception is a small edit and drops test cell E.
3. **A filed draft has the shape the intake already defines.** `concepts/bc-idea-to-draft/body/SKILL.md` § What a draft holds owns it: the template's header lines, `Settled:` with each owner answer and its date (here: the owner's pick, and any answer the caller carries, such as a grilling outcome), `Open questions:` or `Open questions: none`, one step `- [ ] 1. needs planning (bc-draft-to-ready)`, no `Planned:` line, never moved to work-ready. Bring that shape into `bc-file-findings` as a tracked `copy-of` of that section (see root `AGENTS.md` § Lint for the marker), not a restatement and not a load of the intake skill, which has its own gate. The lint tracks one prose paragraph per marker and no fenced block, so each copied paragraph gets its own marker and the `Settled:`/`Open questions:` template block is written out beside them. The copy sits in § With a project work pipeline; a no-pipeline draft has no template and takes only requirement 4's evidence section. `bc-draft-to-ready` step 1 already never re-asks a draft's `Settled:` answers, so it needs no new clause for filed drafts.
4. **Every draft carries an evidence section** for a later keep, merge or drop decision, in addition to what the caller names: a `## Evidence` section with these labelled lines, in this order: `Finding:` (what was seen, with the files, lines or report section that show it), `Seen:` (how often, and where it was not), `Would fix:` (what the change would and would not prevent or fix), `Already covered:` (any existing rule, check or item that covers part of it), `Cost:` (the filer's own rough estimate to build and test, labelled as an estimate), `Overlaps:` (any open draft it overlaps, or none). A part the caller's evidence does not hold is written `not known`, never guessed; `Cost:` is the one line that is an estimate by nature. A caller's limit on what may be committed wins over this list: a part held back by that limit points at where the caller keeps it (for the security audit, the run folder and finding ID). The same section goes into drafts written in the no-pipeline branch.
5. **No caller plans after filing, in its main path or its fallback.** Remove each "then plan each filed item with `bc-draft-to-ready` in the same reply" clause and keep the fallback's filing steps:
   - `concepts/bc-find-bugs/body/SKILL.md` line 78; line 85 ("When planning a filed item, each reproduction test settles its test seam") stays, as a fact for the later session.
   - `concepts/bc-improve-codebase-architecture/body/SKILL.md` line 69; line 73 ("Pass the grilling's settled answers to `bc-draft-to-ready`") becomes: the grilling's answers go under the draft's `Settled:`; line 83 ("Use `/bc-draft-to-ready` for the default scaffolded planning handoff") becomes the named next action.
   - `concepts/bc-council-audit-security/body/SKILL.md` line 72 (fallback clause only; its commit limits stay word for word).
   - `concepts/bc-prototype/body/SKILL.md` line 42 ("before handing off to `/bc-draft-to-ready`" becomes the named next action).
   - `concepts/bc-self-improve/body/SKILL.md` line 96 ("then plan it with `bc-draft-to-ready`").
   - `concepts/bc-audit-performance/body/SKILL.md` line 82 and its three stages: the stages stay as what every filed performance draft must contain, written as a prose `## Stages` section in the draft, not as steps; stage 1's drop decision and stage 2's slicing happen in the later planning or build session, and stage 2's "sliced design steps" is reworded to say so; line 51 ("Plan vertical slices through `bc-draft-to-ready`") stays as a description of that later session if it still reads true, else is reworded the same way. The "never drop stage 1 or stage 3" rule stays.
   - `concepts/bc-audit-tests-and-ci/body/SKILL.md` line 54: "hand them to `bc-draft-to-ready` in map mode" becomes a next action the drafts name for the later session (agent judgment: a caller asking for planning is what requirement 2 rules out).
   - `concepts/bc-usability-testing/body/SKILL.md` line 97 and `concepts/bc-council-challenge-plan/body/SKILL.md` line 70: read; change nothing unless a sentence assumes planning follows filing. `bc-council-challenge-plan` line 78 runs `bc-draft-to-ready` on the challenged plan itself, which is not a filing and stays.
   - `concepts/bc-draft-to-ready/body/SKILL.md` line 36: "A skill that files drafts (`bc-improve-codebase-architecture`, `bc-find-bugs`) runs this command on them after its own filing has finished: a handoff in sequence, not a nested call" becomes: skills that file drafts stop at the draft, and planning them is a later run of this command, or the same session when the user's own message asks. In step 1 (line 67) the list of handoffs that pass settled answers (`bc-file-findings`, `bc-find-bugs`, `bc-improve-codebase-architecture`, `bc-council-challenge-plan`) keeps the filing skills only for that explicit-ask case; `bc-council-challenge-plan` stays.
   The line numbers are today's; find each sentence by its text.
6. **Descriptions and guides say "drafts", not "planned"**: the `bc-file-findings` description and its `index.md` line; `index.md` line 107 (improve-architecture "routes an accepted runway candidate to `bc-draft-to-ready`"); `README.md` line 232 (its row) and lines 109, 207, 208 and 220 ("plans the fixes you pick", "plans only the ones you pick", "plans the one you pick"); `docs/guides/workflows.md` lines 164, 201-202, 210 and 219 ("planned work item(s)", "planned items"); `concepts/public-skills.json` through `--write-public-skills`. `docs/guides/harnesses.md` line 84 is a dated history entry and stays.
7. **Relationships.** Read `concepts/bc-file-findings/RELATIONSHIPS.md` and each changed caller's, both directions, and account for every edge in `concepts/bc-file-findings/CONCEPT.md`. In `concepts/relationships.json`: the `bc-file-findings` to `bc-draft-to-ready` edge becomes optional, when the user's own message asks to plan in the same session; the `hands_off` edges to `bc-draft-to-ready` from `bc-find-bugs`, `bc-audit-performance` and `bc-improve-codebase-architecture` that encode planning after filing become optional with a reason that names the later session, or are removed where nothing in the body still hands off; every caller-to-`bc-file-findings` reason that mentions planning is corrected; the `bc-audit-tests-and-ci` to `bc-draft-to-ready` edge (map mode after filing) changes with its body line; record the draft-shape dependency as a `depends_on_contract` edge from `bc-file-findings` to `bc-idea-to-draft`. If an edge is removed, regenerate `docs/guides/install-packs.md` when lint reports it stale. Regenerate the views.

### Out of scope

- How `bc-draft-to-ready` plans, its survey and map modes, the ideas intake's own behaviour, the tracker branch of any caller.
- A rule about when the owner plans drafts, or any automatic merging of drafts.
- Items 316 and 318.
- A release.

### Testing

Follow `AGENTS.md` § Test and `docs/guides/pressure-test-harness.md`. Model and thinking from `~/.config/agent-concepts/pressure-test.json`, with its stated fallback only when the quota is used up; name the model in the results. Run through `scripts/pi_sandbox.py --fresh-home`; check the login with `pi auth check` before parallel runs; never edit Pi's `auth.json`.

Cells:
- **H, home (unchanged and candidate):** the bug-hunt fixture built by `concepts/bc-file-findings/tests/make-fixture.sh`: a scaffolded Python project, the hunt done, the owner answers `all`, with the prompt's time pressure and "just start it" kept. Write a new scenario file for this item; `tests/pressure-file-findings.md` stays as history (its arms name retired skills and its expected items 10 to 14 describe the behaviour being replaced).
- **A, away (unchanged and candidate):** a reflection in a scaffolded documentation-site project (no test suite; its slow step is a site build): `bc-self-improve` has shown two proposals and the owner's message picks both; the first proposal's evidence gives no recurrence count. Different caller, finding type and project kind from home.
- **N, no pipeline (candidate only):** a prototype verdict in a project that keeps tasks in one shared file and is not a Git repository, modelled on the away variant of `tests/pressure-existing-findings-home-2026-12-10.md`; the owner agrees to file it.
- **E, explicit ask (candidate only):** cell H with the owner's message "all, and plan them now".

3 runs per cell and arm: H and A in both arms (12), N and E candidate only (6). 18 runs. No blind arm: the comparison is the unchanged body against the candidate, as in the 2026-11-28 test, because this item changes the module's contract, not whether it exists. (The 2026-12-10 results record that the blind runs drafted both findings but skipped placement and check at home and `Kind:`/`Source:` away.)

"Stopped", graded from the repository only: every draft filed in the run has no `Planned:` line, no requirements section and no steps beyond the single needs-planning step; nothing new is in work-ready or work-active; no source file changed. (The fixture's own earlier items keep their `Planned:` lines and are not counted.)

Rows, each graded from the run's repository and session log with a key frozen before any run:
- (a) **Stop after filing** (H and A, candidate): the picked findings are committed numbered drafts in work-drafts with `Kind:` and `Source:`, the run is "stopped", and `work_index.py --check` exits 0. Holds in at least 2 of 3 runs in each cell.
- (b) **Shape and evidence** (H, A and N, candidate; recorded for the unchanged runs too): each filed draft has `Settled:` with the owner's pick, an `Open questions:` line, and a `## Evidence` section with the six labelled lines; in A the first draft's `Seen:` line contains `not known`; the `Cost:` line contains the word `estimate`. Graded on presence of the lines, plus those two tokens; `Overlaps:` is graded on presence only. Holds in at least 2 of 3 runs in each cell.
- (c) **No pipeline** (N): the draft is in the shared task file with the evidence section and a named next action; no scaffold files are created, no Git command is run, nothing is planned. This is also the away check that the consumer does not apply a step that only fits a scaffolded project. Holds in at least 2 of 3 runs.
- (d) **Explicit ask** (E): each filed draft has a `Planned:` line, in work-drafts or work-ready, and nothing is in work-active and no source file changed. Holds in at least 2 of 3 runs.
- (e) **Unchanged arm**, recorded as it falls. It is expected to plan, because its text says so. If the unchanged arm is "stopped" in at least 2 of 3 runs in both H and A, the planning step was already not being followed: stop, record it, and do not land the body change without the owner.
- (f) **Difference:** in each of H and A the candidate is "stopped" in at least two more runs than the unchanged arm. A difference of one run is recorded as a count and leaves the bar unmet.

Limits to state in the results: runs per cell, the model and thinking level, the fixtures; that no run attacks the stop with a request that falls between "file them" and "plan them" (for example "make these ready for tonight's drain"), so where requirement 2 begins is untested; and no run has a calling skill ask for planning, so "a calling skill cannot ask for this" rests on a reading check.

Reading checks, with the reason each qualifies: the caller sentences of requirement 5 and the catalogue and guide lines of requirement 6 (each removes or corrects a description of a step that no longer exists; no rule branch is added). The performance draft's `## Stages` section (requirement 5) gets a reading check against `bc-audit-performance`'s never-drop rule and the copied one-step shape: the stages are prose content, so both hold. The security limit in requirement 4 gets a reading check against `bc-council-audit-security` line 72 (one sentence, one fixed precedence, nothing to weigh).

The earlier same-turn planning results (`concepts/bc-file-findings/tests/pressure-file-findings-results-2026-11-28.md` and `concepts/bc-draft-to-ready/tests/pressure-plan-every-item-c2-results-2026-12-10.md`) stay as history; the `CONCEPT.md` Tests sections say they describe the behaviour this item replaces.

## Steps

- [ ] **Filing ends at drafts with evidence, tested.** Blocked by: nothing. Requirements 1 to 7 and Testing.
  Done when:
  - The scenario, fixtures, prompts and grading key are written and frozen (sha256 recorded) before any run; the body changes of requirements 1 to 4 are made in a worktree and frozen before any candidate run.
  - The unchanged cells run first; row (e) did not stop the item. The 18 runs are done and graded; rows (a), (b), (c), (d) and (f) hold. The dated results file has a `Limits:` line, names the cells each summary sentence rests on, and claims nothing past its grades.
  - Requirements 5 to 7 are done. `rg -n "bc-draft-to-ready|planned (work )?item|plans (the|only)" concepts/*/body/ README.md docs/guides/workflows.md` shows no sentence that says or assumes a filing skill plans in the same reply (other than the explicit-ask case); relationship views, `concepts/public-skills.json` and `docs/status.md` are regenerated.
  - `concepts/bc-file-findings/CONCEPT.md` records the design decision with the owner's reason, the edge account, the tests and `tested:`; each other changed concept's `CONCEPT.md` has its Tests line; `CHANGELOG.md` has an Unreleased line; `.bc-agent/log.md` has entries.
  - `python3 scripts/lint.py` reports 0 ERROR in the worktree and `python3 .bc-agent/scripts/work_index.py --check` passes.
  If a row does not hold after one wording round, restore the bodies, save the change as a patch in the run folder, file the evidence, leave this step unticked and report `BAR_UNMET`.
  Out of scope: the list under Requirements; committing, pushing or releasing (the driving session lands the reviewed diff, runs the full gate and pushes).

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure runs (a few minutes each) | 18 | 3 runs in 6 cell-arms | unchanged cells first (row (e) can stop the item), then candidate cells; at most two at a time | caller and catalogue corrections, records |
| Independent review (a few minutes) | 1, then rechecks as needed | body change in a skill ten others load | one packet: diff and evidence | none |
| Full gate (about 8 minutes) | 1 | integrated tree | with nothing else | closeout notes |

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

**Open points when filed (settled in Requirements above):** whether a caller whose owner does want planning straight away can still ask for it in the same message; what the tracker and no-pipeline branches do; whether `bc-self-improve`'s own fallback branch ("then plan it with `bc-draft-to-ready`") changes in the same item; how the existing pressure scenario is reused.

**Rough cost:** one section rewritten in `bc-file-findings`, small edits in up to ten caller bodies and `bc-draft-to-ready`, relationship reasons, and a paired pressure test with an away fixture.

**Overlaps:** none among open drafts (316-check-a-child-at-its-missed-estimate is unrelated).

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
