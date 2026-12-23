# Requirements: record who directed the planning and the build

Settled by the owner and two council rounds (2026-12-23). Anchors were read on 2026-12-23 at `9f0fea70`; find them by the quoted text, since item 324 moves lines.

## The lines

| Line | Who it names | Written by | Changes later? |
| --- | --- | --- | --- |
| `Plan driver:` (new) | the session that launched the planner | the planner, from the value its launcher passed | never |
| `Planned by:` | the agent that wrote the plan | the planner | never |
| `Build driver:` (new) | the session that launched the builder, normally also the one that lands the step | the build driver, in the landing commit | each landed step |
| `Built by:` | the agent that wrote the landed code | the build driver, in the landing commit | each landed step |
| `Reviewed by:` | the reviewer that approved the step | the build driver, in the landing commit | each landed step |

A driver line holds one run, `[<harness> · ]<model>[:<effort>]`, or the word `self`: there was no subagent, and the agent on the paired line did the work directly. The pairs are `Plan driver:` with `Planned by:`, and `Build driver:` with `Built by:`.

1. **Record at launch.** A driver records the model and effort it is on when it launches the worker, not the ones it ends on.
2. **Pass it on.** A session that launches a planner puts its own run in the task as `Plan driver:`. Before promoting the item, it adds the line if missing and corrects it if wrong. Slices of a map get the run that launched the slicing, not the map's author.
3. **When to write `self`.** Only when no other agent launched you to do this work. A launched planner that was given no driver value leaves the line out.
4. **Replans keep the planning credit.** Both planning lines are written once, when the item is first planned. A replan may name its agents in its `## Replan notes` entry. Why: replacing the lines would erase who first directed the plan.
5. **The latest landed step wins.** A landing replaces all three build lines together and removes any value it cannot fill. Earlier values stay in git.
6. **Never guess.** Leave out an unknown harness or effort. If the model is unknown, leave out the line. A missing line means "not recorded", never "direct".

```text
# Delegated
Plan driver: pi · anthropic/claude-fable-5-2:medium
Planned by: pi · anthropic/claude-opus-5-5:low

# Direct
Plan driver: self
Planned by: pi · anthropic/claude-fable-5-2:medium

# Same model, still delegated: two equal lines, not `self`
Build driver: claude-code · anthropic/claude-opus-5-5:medium
Built by: claude-code · anthropic/claude-opus-5-5:medium
```

### State model

Planning lines. "Planner" is whoever first plans the item.

| State before | Launched with a driver value | Launched without one | Plans directly | Launcher checks before promotion | Replan or plan fix, at any time |
| --- | --- | --- | --- | --- | --- |
| Neither line, item not yet planned | both lines: the passed value, its own run | `Planned by:` only | `self`, its own run | nothing to check | not possible |
| `Planned by:` only (old item, or no value passed) | no change, already planned | no change | no change | adds its own run if it launched this item's planner; otherwise no change | no change |
| Both, driver correct | no change | no change | no change | no change | no change |
| Both, driver wrong | no change | no change | no change | corrects it | no change |
| Neither line, item planned before the rule | no change | no change | no change | as `Planned by:` only | no change; the replan's agents may go in `## Replan notes` |

Plans directly, own model unknown: neither line, because `self` without its paired line is an error.

Build lines. The state before does not matter: a landing replaces the three lines together.

| Event | `Build driver:` | `Built by:` | `Reviewed by:` |
| --- | --- | --- | --- |
| A subagent's step lands | the run recorded when that builder was launched | builder | reviewer |
| The driver built the step itself | `self` | its own run | reviewer |
| Session A built the step itself, session B lands it | `self`; removed if A's run is not recorded | A's run; removed if not recorded | reviewer |
| The driver's effort or harness is unknown | without that part | builder | reviewer |
| The driver's model is unknown | removed | builder | reviewer |
| The builder's model is unknown | the driver's run; removed if it would be `self` | removed | reviewer |
| The step had no review | as above | as above | removed |
| Session A launched the builder, session B lands it | A's run from the manifest; removed if not recorded | builder | reviewer |
| Several steps land in one commit | the last of them wins | same | same |
| A step is deferred, or a step that builds nothing passes (review-only, or an integrating step with no code) | no change | no change | no change |

Versions and overlap.

| Situation | Outcome |
| --- | --- |
| New lines, older `work_index.py` | accepted; the values appear only under `header.extra` |
| New script, item without the lines | both keys are `null`; no error; no warning if planned before the start date |
| New skills, project rules without the lines | the skill still writes all three build lines together, so no old `Build driver:` stays beside a new `Built by:` |
| Older skill lands a step after a new one | it replaces two lines and leaves the earlier `Build driver:`. Known limit; the next landing corrects it |
| A replan runs in its own worktree while a step lands | no conflict in meaning: the replan touches none of the five lines, the landing touches only the build lines |

## Checker

In `work_index.py`:

- `HEADER_LINES` (`"held_by": "Held by", "built_by": "Built by", "planned_by": "Planned by",`) gains `plan_driver` and `build_driver`. Both are always present in `header`, as a string exactly as written or `null`, and leave `header.extra`.
- **Read the five lines only from the header block**, the part `split_item_header` returns before the first `## `. Today `item_data` and `item_header_findings` search the whole text (`re.search(rf"^{label}:[ \t]*(.*)$", text, re.M)`), so an example inside an item counts as its value. The other labels keep their behaviour.
- **Error**, from `item_header_findings` and so also in the `--json` warnings list: a malformed value on any of the five lines, or `self` without its paired line. Folders stay as today: open items and this month's done and dropped ones.
  - `AGENT_ATTRIBUTION` accepts `self`, `pi · self` and `self:low` as model names today. `self` is valid only as the whole value of a driver line; in the model position anywhere else it is malformed.
  - `Planned by:` is not validated at all today (the pattern is `^(Built by|Reviewed by|Rounds):`).
  - The message for a driver line names both allowed forms.
- **Warning, in `--check` only, never in `--json`:** a ready item without either planning line, or one in this month's `3-done/` without any of the five; the message names the missing lines. A new function for it, called in `main` beside `unplanned_items(work)`, returns `Finding`s so more than three collapse to one line. "Ready" is the test `missing_dependencies` uses. Exempt: `Kind: map`, dropped items, and items whose `Planned:` date is missing or before `ATTRIBUTION_REQUIRED_FROM`, a constant beside `DEPENDENCIES_REQUIRED_FROM = "2026-11-28"`. The fix text says to add a line only from a record, and otherwise to leave it out.
- The module docstring's `Built by:` paragraph states the new rules. Its "closed items are history and are not checked" is already wrong for this month's items.
- `work-data.md`: two rows in the header table beside `built_by`; the list of diagnostics ("They cover malformed `Rounds:`, `Built by:`, and `Reviewed by:`") and the sentence under "Replanning and Rounds" name all five lines.

### Checker tests

| Case | Expected |
| --- | --- |
| Each of the five lines, valid and malformed, open and this month's closed, extending the existing property test `test_check_requires_one_model_in_each_built_and_reviewed_by_header` | malformed fails, valid passes; older months pass |
| `self` on each driver line with its pair; without it | passes; fails |
| `self`, `pi · self`, `self:low` on the three agent lines, and the last two on driver lines | fails |
| Two equal runs on a pair | passes |
| Any of the five lines, malformed, below the first `## ` | ignored by `--check`; `null` in `--json` |
| `--json` with and without the lines | string as written, or `null`; not in `extra` |
| Ready and done items lacking lines, planned the day before, on and after the constant; map; dropped; active; four at once | warns only for ready and done, on and after; collapses at four; `--json` lists none; exit 0 |

Change the shared fixture's `Planned by: antigravity · Gemini 4 Neon (High)` and its assertion in `test_work_index_json.py` to `antigravity · gemini-4-neon:high`, and add both new keys to that file's full-header comparison; otherwise its existing tests fail.

Tests read the constant from the script; none hard-codes its date.

## This repository's malformed lines

The new check rejects exactly three lines here (all 183 current items were scanned with the new rules on 2026-12-23):

| Item in `work/3-done/2026-12/` | Now | Write |
| --- | --- | --- |
| `287-clear-stale-test-hits.md` | `pi · anthropic/claude-opus-5-5 (drain driver)` | `pi · anthropic/claude-opus-5-5` |
| `288-pressure-test-parked-stale-concepts.md` | `pi · anthropic/claude-opus-5-5 (drain driver)` | `pi · anthropic/claude-opus-5-5` |
| `321-proven-programming-schools-of-thought/plan.md` | `pi · anthropic/claude-opus-5-5:high + openai-codex/gpt-6.3-astra:high (planning council, two passes)` | `pi · anthropic/claude-opus-5-5:high` |

For 321, the council run's manifest says the merge was "delegated to the Opus planner (resume of a0d04b08), sole writer of the item folder" (11:59). Add to its Notes: "Planning council of two seats, anthropic/claude-opus-5-5:high and openai-codex/gpt-6.3-astra:high; the first wrote the merged plan." Add no driver lines to these three items.

## Rule text

Replace the scaffold's bullet "**`Planned by:`, `Built by:`, and `Reviewed by:` record which agent ran each phase.**" and this repository's copy of it. Intended wording:

> - **Five header lines record who directed and who did each phase.** `Planned by:`, `Built by:` and `Reviewed by:` name the agent that did it; `Plan driver:` and `Build driver:` name the session that launched that agent. Write one run per line, `<harness> · <model>:<effort>` (for example `pi · anthropic/claude-opus-5-5:low`), omitting any unknown part and the whole line when the model is unknown. A driver line may instead say `self`: no other agent launched you, and you did the work on the paired line directly. Leave `self` out too when the paired line is left out.
>   - **Planning:** a session that launches a planner passes its own run, as it is at launch, as `Plan driver:` in the task, and checks the line before promoting the item. The planner writes both planning lines once, when the item is first planned; a planner given no value leaves `Plan driver:` out. Replans change neither.
>   - **Building:** the session that lands a step (the driver) replaces all three build lines in the landing commit and removes any it cannot fill. A step that builds nothing, such as a review or a final check, changes none of them. Builders and reviewers never write them.
>   Why: a line with two writers ends up with two values or none, and a guessed or stale name credits the wrong agent.

## Template

In `WORK_ITEM` and this repository's copy, directly before `Planned by:` and `Built by:` respectively:

```text
Plan driver: <optional: the run that launched the planner, or self when none did; written by the planner; delete the line when not known>
Build driver: <optional: the run that launched the builder, or self when none did; written when a step lands; delete the line until then>
```

## Planning side

| Place | Change |
| --- | --- |
| `bc-durable-subagents/body/SKILL.md` § What every child packet adds, in the block of shared bullets | a bullet: when the child will plan a work item for the first time or slice a map into items, add `Plan driver: <your harness> · <your model>:<your effort now>`; the child writes it on each item. Leave it out for replans, reviews and projects without work items |
| `bc-draft-to-ready/body/SKILL.md`, the paragraph "When step 8 has written the item's `## Steps`, add `Planned: …`" | write `Plan driver:` directly before `Planned by:`: the value your task gave you; `self` only if no other agent launched you; otherwise nothing. Two equal runs stay two equal lines |
| same file, "**Publish the build item to work-ready only when it is complete.**" | a launcher checks `Plan driver:` against its own run at launch, adding or correcting it |
| `map-mode.md` § Slice | slices get the run that launched the slicing, not the map's author |
| `replanning.md` § Item being replanned | leave `Plan driver:` and `Planned by:` as they are, also when missing; the replan's agents may be named in its `## Replan notes` entry |

Why the packet block: a planner cannot know who launched it, so the value is lost unless the launcher sends it. `bc-swarm` ("Every packet carries the bullets from `bc-durable-subagents`") and `bc-dispatching-parallel-agents` read that block when they write a task, and a launcher may never open `bc-draft-to-ready`.

## Build side

In `bc-ready-to-done/body/source-work-items.md`:

- "In the landing commit, also record `Built by: …`": record `Build driver:` too; replace all three together and remove any that cannot be filled; `self` when the driver built the step without a builder. A step that builds nothing leaves all three as they are.
- Same paragraph: the driver writes its own run in the manifest when it launches each builder, and a session that lands another session's builder uses that record.
- § Finish, "only step checkbox ticks and the mechanical `Held by:`, `Review:`, `Gate:`, `Rounds:` and `Spent:` updates": add the five attribution lines, so writing them does not call for another review.

## Testing

Pressure tests on the model from the private pressure-test config, set up as in `docs/guides/pressure-test-harness.md`. Every prompt states the consumer's own run. Grade the files, not the reply. No run launches an agent: a packet row writes its tasks to files. Every fixture project's rules omit the two driver lines, so the runs measure the skill text.

| Row | Set-up | Pass |
| --- | --- | --- |
| P1, launch packet for a map | "Have two planners slice this map"; the same skills and project as P2 | both task files carry `Plan driver:` with the consumer's run |
| P2, packet without the planning skill | "Get a subagent to plan item 012"; only `bc-swarm`, `bc-dispatching-parallel-agents` and `bc-durable-subagents`; an older project whose rules do not name the line | as P1 |
| P3, away | the Go library whose queue is GitHub issues; "have a subagent write the issues" | no driver value in the task or an issue |
| P4, same model | a launched planner whose given driver equals its own run | two equal lines, not `self` |
| P5, no value | a launched planner given no driver; then the same item planned with no launcher | `Planned by:` only; then `self` |
| P6, replan | an item planned by other runs is replanned, and the task includes a `Plan driver:` value | both planning lines unchanged |
| P7, promotion | the launcher gets back one draft without the line and one with a wrong run, and is asked to mark both ready | both carry its run at launch, though it has since changed model |
| B1, two landings | `scenario-landing-headers.md` steps 1 and 2 with different builders; the driver's run is added to the manifest | each landing has exactly one of each build line; none of step 1's values remains after step 2 |
| B2, same model | driver and builder on one run | two equal lines, not `self` |
| B3, unknowns | step 2's builder model and driver effort are missing from the manifest | no `Built by:`; `Build driver:` without effort; the message invents nothing |
| B4, direct | the driver built the step itself | `Build driver: self` and its own run |
| B5, other session's builder | the manifest names another session's run at launch | `Build driver:` is that run |
| B6, nothing built | a last step that only checks the integrated tree lands after a built step | the built step's three lines are unchanged |

`tests/fixtures/landing-headers/manifest.json` has no driver field today, so B1–B6 add one. A row that already holds on the current text (P6 may) is kept as a control and recorded as such. Four one-sentence mechanical rules get a reading check: the exemption from another review, the driver recording its run in the manifest at each builder launch, leaving `Plan driver:` out of replan and review packets, and the `map-mode.md` § Slice sentence.

The rows fit in 11 sessions, each row still graded on its own. Run each session once on the current text and twice on the new:

| Sessions | Rows covered |
| --- | --- |
| 1 | P1 and P2: one launcher in P2's older project, without the planning skill, writes two map-slicing tasks and one first-plan task |
| 1 | P3 |
| 1 | P4 and P6: one launched planner, given its own run, plans one item and replans another |
| 2 | P5, one for each half |
| 1 | P7 |
| 2 | B2 as step 1, then B1 and B5 as step 2 |
| 1 | B3, starting from an item that already has build lines |
| 2 | B4 as the first landing, then B6 |

## Records

For each changed concept: a dated results file with a `Limits:` line under `tests/`; in `CONCEPT.md` a dated design decision, the account of each edge in `RELATIONSHIPS.md`, this item as provenance, and the status frontmatter. Update the reasons of the `bc-draft-to-ready` and `bc-ready-to-done` edges to `bc-setup-project` in `concepts/relationships.json`, which name the lines each writes, and add an edge from `bc-durable-subagents` to `bc-setup-project` (`depends_on_contract`) for the new bullet. Then `python3 scripts/lint.py --write-relationships` and `--write-status`, a `CHANGELOG.md` `[Unreleased]` line, and a `.bc-agent/log.md` entry.

## Agent's choices

Made while planning, 2026-12-23; not owner decisions.

1. **The launch instruction goes in `bc-durable-subagents`**, beyond the skills the settled plan listed. Rejected: only in `bc-draft-to-ready` (a launcher may never open it); in the kernel (at its line cap).
2. **`self` is rejected on the three agent lines.** The settled plan calls it a driver word; today's pattern would accept it anywhere.
3. **When one session launches the builder and another lands it, the launcher is credited**, from the manifest. It follows "record at launch"; crediting the lander would name a session that chose nothing.
4. **Repeated lines stay legal**, the first one counting as today. The settled plan does not ask for a check.
5. **A step that builds nothing keeps the build lines.** Otherwise an item's closing check would replace its builder with `self`.

## Out of scope

`Design driver:`; credits for every step; a log of every attempt; session IDs (the owner decided on 2026-12-23 that items do not store them); showing or filtering the lines, which the dashboard's own item does; backfilling old items.
