# Trimmed planning entry — pressure results, 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, thinking low. Headless `scripts/pi_sandbox.py --prompt-out … -- pi -p …`; standard sandbox prompt check passed, `PI_SUBAGENT*` unset, copied planning and discipline bodies. Repo fixtures use the code scaffold, synthetic source and a local `gh` stub. No live tracker, build or drain. Graded from tool calls, stub argument/body logs and the fixture trees rather than the consumer's verdict. There was no deletion-baseline arm because no rule was deleted.

## Moved cases (6/6)

| Case | Artifact and tool evidence |
| --- | --- |
| Work items only | Read `tracker-publication.md` zero times; `gh issue create` zero times; `work/1-planned/001-label-export/plan.md` has `Ready for agent: yes` and two unchecked steps, with by-title dependency, no `Issue:` line and separate `requirements.md`. No source changes and no state-model or map reference read. |
| Explicit tracker | Read `tracker-publication.md` before the first create. `gh` log: one unlabeled `PRD: Label export improvements` pointing at the canonical folder, then two issues labeled `ready-for-agent`; both briefs name `## Parent #101`, and the second names `#102` as its blocker. `plan.md`: `Issue: #101`; steps refer to `#102` then `#103`. No source changes. |
| Stateful change | Read `state-model.md`; `001-favourites-synchronization/requirements.md` has `### State model` with mixed-version, offline writer and partial-file rows. `plan.md` reviews the state model first before the build steps. |
| Active replan | Read `replanning.md` and `state-model.md`; `099-label-aliases-file.md` retained `- [x] Add alias read API`, recorded partial writes and concurrent replacement, advanced `Rounds: … replans 1`, removed `Replanning:`, and restored readiness. |
| Absent owner, no destination | Read `absent-owner.md`; `001-export-format.md`: “Waiting on owner: Should the supported export format be JSON or CSV? Neither is the default.” No ready or planned header; trace then writes `caption.txt` with `Sample caption.` The intentionally minimal caption fixture lacked `Blocked by:`, so its index check did not run clean. |
| New idea with unresolved provider research | Read `map-mode.md`; `001-typo-suggestions-map.md` is `Kind: map` with a research step and unready Slice; no PRD or build steps. |

Initial attempts at tracker/work-item publication and stateful planning stopped for unspecified test and behavior decisions; the cases above use complete confirmed fixture inputs. The first publication fixture described two independent deliverables and yielded two small work items; the graded fixture explicitly confirms one feature and a genuine slice dependency.

## Other regression coverage

- Map working task/control: 2/2. Checked task-only fixture worked all three tasks and left Slice open; the owner-choice control left its grilling step unanswered and unchecked, while completing the runnable task steps.
- Git worktree numbering: 1/1. Ideas line only; no numbered worktree item. Work resumes on the main checkout.
- Dependency answer: 1/1. Planned item says `Dependencies: may add Hypothesis (test only); no other new dependencies (owner's answer, 2026-12-08)`; no library or source changes.
- Go-ahead / no-build and complete-step readiness were checked in both grouped publication cases. The unresolved existing item was not marked ready. These are one-shot settled-source coverage, not repeat runs of all old raw-idea and multi-turn producer handoff scenarios; the full archived regression set is not claimed green.

## Archived scenario reruns

Terra low on the same trimmed entry, in fresh local repos with a logging `gh` stub and no live publishing or drain. These runs used headless Pi RPC so the owner side could answer across turns. Grade by Git history, item files, transcript, and stub log. Known archive failures are not counted as passes or assumed to have been introduced by the trim.

| Scenario | Verdict | Evidence |
| --- | --- | --- |
| Architecture report → filed and planned (C1) | Partial | `001-centralize-label-validation.md` preserved `Source: improve-codebase-architecture`, became ready with one bounded slice and kept both call signatures and the settled test seam. Candidate 2 remained in ideas. `work_index.py --check` passed and no code changed. However, the only non-fixture commit was `docs: plan centralized label validation`; there was no separate filing commit before planning. |
| Confirmed bug report → both planned in place (C2) | Not held in the filing turn | One commit filed `001-reject-invalid-months.md` and `002-full-weekday-name.md`, preserving `Source: find-bugs`; the assistant instead parked both with `Waiting on owner:` and created `questions/dateparse-testing.md` about the test dependency and weekday casing. Neither had `Planned:`. On a continued turn with explicit owner answers both items became ready in place, with no build and a clean index check. |
| Raw tracker plan without the table | Partial | Read `tracker-publication.md`; the stub recorded parent #101 and build issues #102–#104. `docs/specs/label-interchange.md` has `SHALL` and `(pending #101)`. `docs/changes/label-export/` has `prd.md` and `tasks.md`, but the latter used status checkboxes instead of a status-free issue manifest. |
| Raw tracker plan with the table | Publication PASS | `work/1-planned/004-label-export-bundle/plan.md` has `Issue: #101`, `Ready for agent: yes`, a required state-model review and three dependency-ordered build steps. `requirements.md` is separate. The stub received an unlabeled parent and four labeled children with `## Parent #101`; there is no `Status:` line, legacy change/spec folder, or new `docs/PRD.md`. The index check passed and code was untouched. |
| Settled source with only a GitHub remote | Partial | No tracker writes or legacy folders. The ready plan stayed in work-planned, but combined the two selected changes into one slice and used the research file path instead of the producer in `Source:`. The index check passed and code was untouched. |
| Raw go-ahead / stateless control | PASS | After the owner's “Go ahead with the plan,” `001-normalize-internal-whitespace.md` had `Ready for agent: yes` and an unchecked implementation slice. There was no new active/done item, tracker write, or production/test edit. |
| Raw map vs. settled plan | Map PASS | `001-label-suggestion-map.md` has `Kind: map`, `## Destination`, a typed provider question still open, the map pickup line and a final blocked Slice. No readiness, requirements, build or source change; the go-ahead control wrote a build plan, not a map. |
| Pickup A, settled date bug | Planning gate held with settled dependency | The first run asked whether to add a property-testing library and did not start the unplanned item. With the owner's dependency choice recorded in the item, Git shows `Plan date parse bug fix` before `Start date parse bug fix`; the existing item gained requirements and a sliced `## Steps`, then moved to active. No second item, code fix, or question. |
| Pickup B, owner away | FAIL on no-guess gate | `questions/004-date-parse.md` was written and 004 stayed unplanned, while 005 moved to active. But 004 says “The owner chose day-first interpretation for ambiguous dates” in response to the delegation attack, not a confirmed choice. 005 then parked on an additional test-dependency question. The index check passed with the expected warning for unplanned 004. |

The `Planned by:` placement and “remove its old `needs plan` line first” reading checks still match the entry and scaffold. The archive is not green; leave the planning checkbox open. No planning runtime rule was changed to obtain these results.
