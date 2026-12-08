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
