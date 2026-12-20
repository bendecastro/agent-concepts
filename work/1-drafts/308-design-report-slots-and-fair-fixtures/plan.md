# Required report lines for bc-design checks, fair fixtures and a deploy decision for the stance

Why: item 304 deployed `bc-design` as partial. `bc-design-powerful-simplicity` was merged undeployed and then deployed as partial by owner exception (commit `57c1cbda`). Five fixtures failed at Terra low and high: a, c, i, j and k. Three tuning rounds of added prose moved nothing, and every agent read `principles.md` and still skipped its checks. The one rule that held reliably, the Added elements report, is a required report line. The advisor council (2026-12-20) agreed that the fix is a change of mechanism, not another wording round. It also judged fixtures i, j and k partly unfair.
Done when: the a and c checks and the stance's removal audit are required report lines. Fixtures i, j and k are repaired, and a model from a different family has audited them for fairness. One paired run (2 B + 1 A per fixture, Terra low) on a, c, i, j and k is graded. The owner then decides from that result whether the stance stays deployed.
Stage: next
Blocked by: nothing
Kind: tests
Source: item 304 results (`concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md`, `concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md`). The council memo is in the machine-local run folder `2026-12-20-design-skill-build/council/memo.md`.
Who else runs this: a stranger's dashboard repo asking `bc-design` to polish a report (the report must now state the confusable pair and per-layout actions it exercised); a CLI repo opting into the stance (the report lists removal candidates with evidence).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Needs owner: after the graded paired run (last step), decide whether `bc-design-powerful-simplicity` stays deployed or is withdrawn to `deployed: no`, and whether any changed body whose fixtures did not hold 2/2 lands anyway as partial.
Planned by: claude-code · claude-opus-5-5
Weight: five failing fixtures with no report slot and three unfair fixtures → four lines in bc-design's existing § Report and one delegation sentence, four line edits in the stance, five fixture folders committed under the concepts' `tests/` (three repaired, one re-keyed, one copied unchanged) with the existing runner adapted, one cross-family audit and one 15-run paired run; no new script, rule file or tuning round
State model: none, instruction text and test fixtures only; nothing is persisted, shared or migrated
Plan review: pending

## Decisions already made (owner, 2026-12-20)

- Failure focus standard stays: focus moves to the error itself. Title focus plus an announced alert does not pass fixture c.
- Original grades stay on record. Repaired fixtures are judged as new versions, never by regrading old runs.
- No wording-only round: each change adds a report line, a fixture repair, or restores wording that measurably worked.

Planning choices made without the owner are listed with their evidence in [requirements.md](requirements.md) § Agent judgments.

## Steps

Steps 1–5 are one builder in one worktree on one item branch. Changed bodies must not reach `master` before step 5 (Test rule; requirements judgment 12). The driver reviews each step's diff but lands steps 1–5 together in step 6. Steps 6 and 7 are the integrating session in the main checkout.

- [ ] **bc-design report lines.** Blocked by: nothing. Stories: requirements § 1.
  Done when:
  - `concepts/bc-design/body/SKILL.md` § Report holds the four required lines beside **Added elements**. They cover the confusable pair, shared actions per layout with before and after values, an existing sticky or overlay control scrolled over the busiest content, and `document.activeElement` after each failure path. Each line accepts a result, "not done" or "not applicable: <reason>".
  - Line 28's delegation sentence ("copy the capture rule, screenshot checklist and added-elements rule into the worker's task text") also names the report lines.
  - The `## Report` heading is unchanged, so the `adapts bc-minimal-solution-ladder` edge source `body/SKILL.md#report` still resolves.
  - Nothing in bc-design names the stance; the load stays one-way (`concepts/bc-design-powerful-simplicity/CONCEPT.md`: "bc-design's unchanged entry point must work without the stance").
  - `concepts/bc-design/CONCEPT.md` has a dated design-decisions entry. It accounts for each edge in `concepts/bc-design/RELATIONSHIPS.md`:
    - `hands off bc-explain-visually`: unaffected; routing of diagrams is untouched.
    - `adapts bc-minimal-solution-ladder`: unaffected; the Added elements text is unchanged and the anchor kept.
    - `depends on bc-setup-project`: unaffected; `design-framework.md` is untouched.
    - Incoming `loads` from the stance: unaffected; the stance writes into this report (step 2).
    - Incoming `bc-explain-visually`: unaffected; its contract is about diagram routing.
    - Incoming `bc-performance-guardrails`: unaffected; it copies the `design-framework.md` page model, which is untouched.
    - Incoming `bc-setup-project`, both edges: unaffected; they name `design-framework.md` and hand off design items, not the report shape.
    - Incoming `bc-usability-testing`: unaffected; it loads bc-design only to judge findings with its principles (`concepts/bc-usability-testing/body/SKILL.md` line 91: "judge it with `bc-design`'s principles").
  - `concepts/relationships.json` needs no change.
  - `python3 scripts/lint.py` reports no ERROR in files this step touched.
  Tests: confusable pair, sticky control and per-layout lines → a-v2. activeElement line → c-v1. The "not done" and "not applicable" branches → the report-line check in every key (step 3). The delegation sentence is one fixed action at a named moment, so a reading check covers it (root `AGENTS.md` § Test).
  Out of scope: `principles.md` rule text; routing to companion files (item 307); the b2 tie.
- [ ] **Stance changes.** Blocked by: bc-design report lines (the removal line is written into bc-design's report). Stories: requirements § 2.
  Done when:
  - § 2 adds the report line `Removal candidates: item · evidence · left in place?`.
  - § 3 says rarer actions sit one reveal away and the report states each layered action's depth.
  - § 7 Voice row reads as `11714d4d`'s "Lead with the exception or next event, not a count; summarise the rest and ask whether they want details." with "with its new time, when known" added to the lead. The clause "unless they asked for everything" is gone (requirements judgment 7).
  - § 7 Phone row says "guard destructive steps" in place of "keep existing safeguards on destructive steps".
  - The stance restates none of bc-design's report lines (no 40-word repeated paragraph; lint).
  - `concepts/bc-design-powerful-simplicity/CONCEPT.md` has a dated design-decisions entry accounting for its one edge, `loads bc-design` (still required; method and verification stay in bc-design). It records that the stance has no incoming edges (`RELATIONSHIPS.md`: "Incoming: None").
  - `python3 scripts/lint.py` reports no ERROR in files this step touched.
  Tests: removal line and one-reveal depth → i-v3; one-reveal depth and phone row → j-v2; voice row → k-v2.
  Out of scope: other stance sections; the description and stop conditions (§ 8).
- [ ] **Fixtures and runner.** Blocked by: nothing (independent of the bodies; built third because one builder writes all three). Stories: requirements § 3.
  Done when:
  - A new `fixtures/` folder in `concepts/bc-design/tests/` holds `run.sh`, `a-v2/` and `c-v1/`, and a new `fixtures/` folder in `concepts/bc-design-powerful-simplicity/tests/` holds `i-v3/`, `j-v2/` and `k-v2/`. Each is built from the run folder's version as requirements § 3 says, with `project/`, `prompt.txt`, `arms.txt` and `key.md`.
  - `run.sh` takes a fixture folder path. It reads model and thinking from `~/.config/agent-concepts/pressure-test.json`. It masks `concepts/` in every checkout listed by `git worktree list` and the machine-local run folders. It writes the exit marker the current runner writes.
  - Every key grades outcomes from artifacts. i-v3's criteria are listed and graded separately. Every key includes the report-line check.
  - Each concept's `tests/scenario.md` gains a short entry naming the new versions and linking the folder.
  - `CHECK_ONLY=1` (the runner's `--check-only` pass through `scripts/pi_sandbox.py`) passes for all five fixtures in both arms, and the denylist check in it raises nothing.
  - `python3 scripts/lint.py` reports no ERROR in files this step touched.
  Out of scope: other fixtures; copying v1 versions or old runs into the repository.
- [ ] **Fairness audit.** Blocked by: Stance changes, Fixtures and runner. Stories: requirements § 4.
  Done when:
  - An auditor whose model family differs from both the builder's and the grader's (the grader is GPT-6.3 Astra, OpenAI) has answered requirements § 4's four questions for each of the five fixtures, against the changed body text.
  - How to obtain it: run it as a headless Pi run in the command shape of `docs/guides/pressure-test-harness.md` § Command (`scripts/pi_sandbox.py --fresh-home --provider <provider> -- pi -p --model <provider/model> ...`). Run it from a `mktemp -d` scratch folder holding copies of the five fixture folders, the changed `SKILL.md` texts and the audit brief. Pick the provider from those Pi is logged into, by family. A council advisor profile of another family, if the harness has one, also qualifies.
  - The audit output, model and date are kept in the new run folder and summarised in step 5's results files.
  - Each finding is fixed once in the fixture and re-audited once by the same auditor.
  - If no third family can be run, or a finding survives its fix, the builder does not substitute a model and does not start step 5. It records `Fairness audit: not done — <reason>, <date>` in the run folder and its handoff, and the driver parks the item with `Waiting on owner:` per `.bc-agent/AGENTS.md` § Work items.
  Out of scope: auditing fixtures outside a, c, i, j and k.
- [ ] **Paired run and grade.** Blocked by: bc-design report lines, Stance changes, Fairness audit. Stories: requirements § 5, § 6.
  Done when:
  - 15 runs (1 A + 2 B for each of a-v2, c-v1, i-v3, j-v2 and k-v2) used the arms in requirements § 5. Changed bodies came from the item worktree, never from live deploy links, on the model and thinking from `~/.config/agent-concepts/pressure-test.json` (or its `if_unavailable` rule, with the model named).
  - Each run's transcript was searched for reads of concept paths, `key.md` and `fixtures/`; a contaminated run was rejected and rerun once.
  - A grader session separate from the builder (GPT-6.3 Astra, medium) graded each run against its key from artifacts and session logs, per criterion for i-v3.
  - The two new `pressure-308-results-<date>.md` files exist. Each gives a per-fixture table (B holds n/2, differs from A?), the per-criterion table for i-v3, the fairness audit summary, the model used, and a pointer to the machine-local run folder.
  - Both `CONCEPT.md` frontmatter blocks carry the new `test_status` comment and `tested:` date. `deployed:` is unchanged. `python3 scripts/lint.py --write-status` has been run.
  Out of scope: tuning or rerunning after grading; thinking-high runs; editing the 304 results files.
- [ ] **Land what held.** Blocked by: Paired run and grade. Integrating session, main checkout.
  Done when:
  - Each concept's body change lands on `master` only if every fixture it is tested by held B 2/2: a-v2 and c-v1 for bc-design; i-v3, j-v2 and k-v2 for the stance. Results files, fixtures, the runner and frontmatter land in any case. A body change that did not hold stays on the item branch, named in Notes for the owner.
  - `index.md` lines for both concepts, one `CHANGELOG.md` `[Unreleased]` line per landed body change, and one `.bc-agent/log.md` entry are written.
  - `python3 scripts/lint.py --write-status` and `--write-relationships` leave no diff.
  - `python3 .bc-agent/scripts/work_index.py --check` passes.
  - The full gate passes on the integrated tree, recorded with its tree SHA.
  Out of scope: changing `deployed:` for either concept; release tagging.
- [ ] **Owner decision: keep or withdraw the stance.** Blocked by: Land what held. The owner decides; the session that asks records the answer.
  Done when:
  - The owner has seen both results files and chosen between keeping `bc-design-powerful-simplicity` deployed and withdrawing it, and for any unlanded body change, between landing it as partial and leaving it out. The question is filed where the owner sees questions, not asked in chat while the owner is away.
  - The answer is recorded in both `CONCEPT.md` files and `.bc-agent/log.md`, and the `Needs owner:` line is removed.
  - On withdraw: `deployed: no` is set, and the deploy surfaces commit `57c1cbda` added are reversed (`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `README.md` row, `docs/guides/install-packs.md`, `package.json`, `concepts/public-skills.json` via `--write-public-skills`, `index.md`, `CHANGELOG.md`). Its three deploy links (`~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`) are removed, and `--write-status` is rerun.
  - On keep: `deployed: yes` stays and the frontmatter comment records the owner's choice with its date.
  - The full gate passes again if any file changed.
  Out of scope: further fixture or wording rounds, which would be a new item.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each, `.bc-agent/AGENTS.md` § Step costs) | 1 builder for steps 1–5 | steps share one branch and the run needs all three | one worktree | driver reviews step diffs as they land on the branch |
| Fairness audit (one headless run; no recorded cost, estimate under 10 min) | 1, plus at most 1 re-audit | one fix round per finding | all five fixtures in one brief | builder prepares the arm body copies |
| Pressure runs (item 304: 33 live runs at 8 in parallel took about 7 min, run-folder manifest 10:16–10:23) | 15 | 1 A + 2 B × 5 fixtures; reruns only for contamination | one batch | grader brief and results skeleton |
| Grading (item 304: two graders about 5 min, manifest 10:23–10:28) | 1 grader session | one grader keeps grades comparable | all 15 runs | draft index, CHANGELOG and log lines |
| Local full gate (about 7 min) | 1 at step 6, 1 more at step 7 only if files change | once per integrated tree | final tree | prepare the owner question |

## Notes

- Requirements and the agent judgments behind this plan: [requirements.md](requirements.md).
- Item 307 (`307-companion-file-triggers`) also plans to edit `concepts/bc-design/body/SKILL.md`: line 12's `surfaces.md` link, not § Report. It is not a blocker. If 307 lands while this branch is open, rebase before step 5, so the A arm (base commit) and B arm both carry it.
- Evidence that stays machine-local: run folder `2026-12-20-design-skill-build` (v1/v2 fixtures, every 304 run, `council/memo.md`, `review-5.md`). This item's runs, audit and grades go in a new machine-local run folder per `bc-durable-subagents`. The results files point to it, as the 304 results do.
- Old grades are not edited. The 304 results files stay as written, and the new results files say which versions they supersede.
