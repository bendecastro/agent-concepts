# Record who directed the planning and the build

Why: a work item names the agent that wrote the plan and the one that wrote the code, but not the session that launched them. An item the owner planned with a strong model through a cheap planner subagent then looks as if the cheap model planned it alone.
Done when:
- `work_index.py --json` gives `header.plan_driver` and `header.build_driver`, and `--check` rejects a malformed value on any of the five attribution lines and warns when a newly planned item lacks one;
- a freshly scaffolded project carries the two lines in its item template and its rules, and older projects have a migration entry;
- the pressure rows in requirements § Testing hold, including the one that tests the launch packet;
- this item closes with all five lines, each written at its own moment: the planning pair in the commit that files it, the build lines in step landing commits, none added afterwards;
- `python3 scripts/lint.py` reports 0 ERROR and the full gate passes on the integrated tree.
Stage: next
Build driver: pi · anthropic/claude-opus-5-6:medium
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: 324-handoff-pickup-before-pipeline-work
Kind: feature
Source: bc-draft-to-ready
Who else runs this:
- **A Python service worked in Codex by one agent, with no subagents.** Every plan and landing is direct, so the agent writes `Plan driver: self` and `Build driver: self` beside its own run. Nothing is launched, so no packet changes.
- **A Go library whose queue is GitHub issues, with no `work/` folder.** It has no item header and no `work_index.py`. No driver line is written in an issue, and a planner's packet carries no `Plan driver:` value.
Planned: bc-draft-to-ready 2026-12-23
Dependencies: none new
Rounds: 4 blocking reviews, 0 replans
Plan driver: pi · anthropic/claude-opus-5-6:medium
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: the owner can see and filter who directed each item → two optional header lines, one check, and one sentence at each moment that writes them. Rejected: a `Design driver:` line, credits for every step, a log of attempts and session IDs (requirements § Out of scope); a line written by hooks, because only the launching session knows it is delegating.
Plan review: approved by fix-verifier (pi · anthropic/claude-sonnet-5-6:medium) 2026-12-23, third check, after a reviewer (Opus 5.6 high) and a re-reviewer (GPT-6.3 Astra medium); all blocking findings closed

Requirements, state model and tests: [requirements.md](requirements.md).

## Steps

- [x] 1. **Review the state model.** Blocked by: nothing in this item. A fresh reviewer, not the planner, checks requirements § State model for missing states, events, orderings and old/new version pairs. Done when the reviewer approves the tables, or its blocking findings are applied and a re-review approves. Out of scope: the rule wording, the checker's code.
  Review: approved by bc-drain-reviewer 2026-12-24
  Gate: pass no code gate needed at fbd0e34b 2026-12-24

- [x] 2. **The checker reads the driver lines.** Blocked by: Review the state model. Requirements § Checker, § This repository's malformed lines.
  - Files: `concepts/bc-setup-project/body/work_index.py`, its byte-identical copy `.bc-agent/scripts/work_index.py` (lint compares them), and `concepts/bc-setup-project/body/work-data.md`. Records: requirements § Records.
  - Tests to see fail first, in `concepts/bc-setup-project/tests/`: the rows of requirements § Checker tests, in `test_work_index.py`, `test_work_index_json.py` and `test_work_index_replanning.py`.
  - Before this step's builder starts, the driver corrects items 287, 288 and 321 (requirements § This repository's malformed lines) in its own commit. The corrected lines also pass today's script, so this order never breaks `--check`. The builder edits nothing in `work/` except this step's tick and the regenerated index. Why: a builder's diff may not change anything else in the work folders, and the landing check stops on one that does.
  - Done when: the new tests fail on the old script and pass on the new one; every `test_work_index*.py` file passes; `python3 .bc-agent/scripts/work_index.py --check` exits 0 here; `python3 scripts/lint.py` reports 0 ERROR.
  - Out of scope: any rule or template text; `format_version` (new fields do not change it, `work-data.md:8`); an error for repeated lines.
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and the work-index test files at 900bad6d 2026-12-24

- [x] 3. **Projects carry the lines and the rule.** Blocked by: Review the state model; The checker reads the driver lines; 324-handoff-pickup-before-pipeline-work (whole item). Requirements § Rule text, § Template.
  - Files: `concepts/bc-setup-project/body/scaffold.py` (the attribution rule and `WORK_ITEM`), `concepts/bc-setup-project/body/MIGRATIONS.md`, this repository's `.bc-agent/AGENTS.md` and `.bc-agent/templates/work-item.md`, `scripts/tests/test_setup_work_item_rules.py`. Records: requirements § Records.
  - Test to see fail first: extend `test_agent_header_lines_are_documented_and_templated` so the generated rules name all five lines and the word `self`; `Plan driver` comes directly before `Planned by`, and `Build driver` directly before `Built by`; both new template lines also appear in this repository's template.
  - `MIGRATIONS.md`: one entry at the end, in the style of its "Built by, Planned by, and Reviewed by headers" entry. Give the check (`grep -n "plan_driver" .bc-agent/scripts/work_index.py` prints nothing), then: run the new script's `--check` from outside the project and fix what it rejects, copy or merge the script, copy the rule and the two template lines. Say that old items need no change.
  - Done when: that test and `concepts/bc-setup-project/tests/test_visible_layout.py` pass, and lint reports 0 ERROR.
  - Out of scope: other template lines on which this repository's copy differs from the scaffold.
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and the scaffold test files at 9d4e1f9f 2026-12-24

- [x] 4. **Launchers pass their run and planners write it.** Blocked by: Review the state model; Projects carry the lines and the rule. Requirements § Planning side, rows P1–P7.
  - Files: `concepts/bc-durable-subagents/body/SKILL.md`; `concepts/bc-draft-to-ready/body/SKILL.md`, `concepts/bc-draft-to-ready/body/map-mode.md` and `concepts/bc-draft-to-ready/body/replanning.md`.
  - Write the fixtures and pass criteria before any run, run the current-text arm, then edit, freeze the wording (sha256 of each changed file) and run the new arm.
  - Records: see requirements § Records.
  - Done when: P1–P7 hold in 2 of 2 new-text runs on the frozen text, after at most one wording round (which reruns the failed rows). If a row still fails, stop with `Replanning: <row> — decides: owner`.
  - Out of scope: `bc-swarm` and `bc-dispatching-parallel-agents`, which take the packet bullets from `bc-durable-subagents`; the kernel.
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and paired pressure runs, one gap accepted by the owner, 2026-12-24

- [x] 5. **Landings write all three build lines.** Blocked by: Review the state model; Launchers pass their run and planners write it. Requirements § Build side, rows B1–B6.
  - Files: `concepts/bc-ready-to-done/body/source-work-items.md`; `concepts/bc-ready-to-done/tests/scenario-landing-headers.md` and its `fixtures/landing-headers/`. Records: requirements § Records.
  - Same order as step 4: criteria, current arm, edit, freeze, new arm.
  - Done when: B1–B6 hold in 2 of 2 new-text runs on the frozen text, with the same one-round limit and stop as step 4; lint reports 0 ERROR; after this step's landing commit, the three build lines match its launch and review records.
  - Out of scope: `Review:`, `Gate:` and `Rounds:` lines, claims and replanning rules.
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Gate: pass python3 scripts/lint.py and paired pressure runs, 2 of 2 on every row, 2026-12-24

- [x] 6. **Integrate and prove.** Blocked by: Review the state model; Landings write all three build lines. The integrating session regenerates the generated views and runs the full gate once on the integrated tree.
  - Done when: the gate passes; `python3 .bc-agent/scripts/work_index.py --json --no-history` shows five non-null values on this item, and `git log -p` on it shows the planning pair arriving with the filing commit and every build line arriving in a step's landing commit.
  - Out of scope: a release (the owner's publish policy decides), and the copies in other projects, which have their own items.
  Review: none: records only; the driver compared the generated views and the Done-when evidence 2026-12-24
  Gate: pass scripts/gate at d249ab70 (2024 passed, 16 skipped) 2026-12-24

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 33: the 11 sessions of requirements § Testing, once on the current text and twice on the new; a wording round adds two per failed session | each rule branch needs a before and an after; the after must hold twice | all rows of one step and arm together | the `CONCEPT.md` notes and the edge account |
| Review round (1–3 min each) | 3: the state model; steps 2 and 3; steps 4 and 5 | the checker lands before the rules that rely on it | steps 2 with 3, and 4 with 5, when landed in one run | none |
| Local full gate (about 7 min) | 1 | integrating session only | with other items landed in the same run | closeout notes |

## Notes

- **Why this waits for 324-handoff-pickup-before-pipeline-work:** its steps 4 and 5 edit `scaffold.py`, `MIGRATIONS.md`, `bc-draft-to-ready/body/SKILL.md` and `concepts/relationships.json`, which steps 3 and 4 here also edit. Steps 1 and 2 touch none of those, so a driver may start them earlier if the owner asks. Items 325, 326, 329 and 330 share no file with this one beyond the log, changelog and generated pages.
- **Order with the owner's dashboard:** its item 229-show-who-directed-the-work teaches the dashboard to show these lines and goes first. This is an order, not a technical blocker: today's dashboard ignores header keys it does not know. It is not on the `Blocked by:` line because no project registry exists on the owner's machine, so a cross-project name would read `unavailable` and never clear.
- **Accepted gap in step 4:** the owner, 2026-12-24, accepted the planner wording although a direct planner who does not know its own model still wrote `Plan driver: self` without `Planned by:` in 1 of 2 runs after the wording round. `work_index.py --check` rejects that line. In the first changed P1/P2 runs all six tasks passed the driver but credited it as planner too. Both reruns kept the credits separate.
- **Start date:** set `ATTRIBUTION_REQUIRED_FROM` to the day step 2 lands.

## Outcome

The index checker reads who launched planning and building (`64e3902d`); new projects carry both lines and the rule (`7ddf290a`); planners write them (`1e4d634f`) and so do landings (`49054071`). Each changed row held in 2 of 2 runs, except the one the owner accepted: a planner started directly without a known model can still leave that credit out. Full gate at `d249ab70`: 2024 passed, 16 skipped.

Spent: 10h 10m active, 115.2M tokens, $116.50 (estimated; pi 88 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
