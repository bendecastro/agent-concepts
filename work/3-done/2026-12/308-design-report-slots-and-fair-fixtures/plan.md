# Required report lines for bc-design checks, fair fixtures and a deploy decision for the stance

Why: item 304 deployed `bc-design` as partial. `bc-design-powerful-simplicity` was merged undeployed and then deployed as partial by owner exception (commit `57c1cbda`). Five fixtures failed at Terra low and high: a, c, i, j and k. Three tuning rounds of added prose moved nothing, and every agent read `principles.md` and still skipped its checks. The one rule that held reliably, the Added elements report, is a required report line. The advisor council (2026-12-20) agreed that the fix is a change of mechanism, not another wording round. It also judged fixtures i, j and k partly unfair.
Done when: the a and c checks and the stance's removal audit are required report lines. Fixtures i, j and k are repaired, and a model from a different family has audited them for fairness. One paired run (2 B + 1 A per fixture, on the pressure model and thinking in `~/.config/agent-concepts/pressure-test.json`) on a, c, i, j and k is graded. The owner then decides from that result whether the stance stays deployed.
Stage: next
Blocked by: nothing
Kind: tests
Source: item 304 results (`concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md`, `concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md`). The council memo is in the machine-local run folder `2026-12-20-design-skill-build/council/memo.md`.
Who else runs this: a stranger's dashboard repo asking `bc-design` to polish a report (the report must now state the confusable pair and per-layout actions it exercised); a CLI repo opting into the stance (the report lists removal candidates with evidence).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Rounds: 3 blocking reviews, 0 replans
Planned by: claude-code · claude-opus-5-5
Built by: claude-code · claude-opus-5-5
Reviewed by: claude-code · claude-opus-5-5:high
Weight: five failing fixtures with no report slot and three unfair fixtures → four lines in bc-design's existing § Report and one delegation sentence, four line edits in the stance, five fixture folders committed under the concepts' `tests/` (three repaired, one re-keyed, one copied unchanged) with the existing runner adapted, one cross-family audit and one 15-run paired run; no new script, rule file or tuning round
State model: none, instruction text and test fixtures only; nothing is persisted, shared or migrated
Plan review: reviewer subagent (Claude Opus 5.5), approved 2026-12-20 (round 3, targeted fix check) after two rounds of changes

## Decisions already made (owner, 2026-12-20)

- Failure focus standard stays: focus moves to the error itself. Title focus plus an announced alert does not pass fixture c.
- Original grades stay on record. Repaired fixtures are judged as new versions, never by regrading old runs.
- No wording-only round: each change adds a report line, a fixture repair, or restores wording that measurably worked.

Planning choices made without the owner are listed with their evidence in [requirements.md](requirements.md) § Agent judgments.

## Steps

Step 1 lands on its own; it changes no deployed body. Step 2 is one builder in one worktree, and its diff is the drain's landing unit, so no changed body reaches `master` before the paired run (Test rule; requirements judgment 12). Trade-off: the drain reviews the body text only after the run, so a review finding on the body text goes into the owner question in step 3, not into a rerun.

- [x] **Fixtures and runner.** Blocked by: nothing. Stories: requirements § 3.
  Done when:
  - A new `fixtures/` folder in `concepts/bc-design/tests/` holds `run.sh`, `a-v2/` and `c-v1/`, and a new `fixtures/` folder in `concepts/bc-design-powerful-simplicity/tests/` holds `i-v3/`, `j-v2/` and `k-v2/`. Each is built from the run folder's version as requirements § 3 says, with `project/`, `prompt.txt`, `arms.txt` and `key.md`.
  - `run.sh` takes a fixture folder path. It reads model and thinking from `~/.config/agent-concepts/pressure-test.json`. It masks `concepts/` in every checkout listed by `git worktree list`, plus the machine-local roots `${XDG_STATE_HOME:-$HOME/.local/state}/bc-swarm` and `${XDG_STATE_HOME:-$HOME/.local/state}/bc-drain`. It writes the exit marker the current runner writes.
  - `run.sh` takes the output folder as an argument, refuses any path inside a checkout listed by `git worktree list`, and writes nothing under the repository; runs, check-only output and session logs go to the new machine-local run folder.
  - Every key grades outcomes from artifacts. i-v3's criteria are listed and graded separately, and its key has no tie-blocks-deployment line (the results record only "differs from A?"). Every key includes the bc-design report-line check as its own criterion.
  - Each concept's `tests/scenario.md` gains a short entry naming the new versions and linking the folder.
  - `CHECK_ONLY=1` (the runner's `--check-only` pass through `scripts/pi_sandbox.py`) passes for all five fixtures in both arms, and the denylist check in it raises nothing.
  - `python3 scripts/lint.py` reports no ERROR in files this step touched.
  Out of scope: other fixtures; copying v1 versions or old runs into the repository; any body file.
  Notes:
  Built by: claude-code · claude-opus-5-5
  Reviewed by: claude-code · claude-opus-5-5:high
  Review: approved by reviewer at 56f3ea89..953d2efc 2026-12-20
  Review notes carried to step 2 (not blocking): the a-v2 and c-v1 `arms.txt` say "git master" where requirements § 5 says step 2's base commit; `run.sh` should print a line when `MODEL` or `THINKING` overrides the config, mask the fixture folder itself, set its exit trap before creating the output folder, and pass `--die-with-parent` so a killed runner leaves no orphan.
- [x] **Body changes, fairness audit, paired run and grade.** Blocked by: Fixtures and runner. Stories: requirements § 1, § 2, § 4, § 5, § 6.
  Done when, for the bc-design report lines (requirements § 1):
  - `concepts/bc-design/body/SKILL.md` § Report holds the four required lines beside **Added elements**. They cover the confusable pair, shared actions per layout with before and after values, an existing sticky or overlay control scrolled over the busiest content, and `document.activeElement` after each failure path. Each line accepts a result, "not done" or "not applicable: <reason>".
  - Line 28's delegation sentence ("copy the capture rule, screenshot checklist and added-elements rule into the worker's task text") also names the report lines.
  - The `## Report` heading is unchanged, so the `adapts bc-minimal-solution-ladder` edge source `body/SKILL.md#report` still resolves.
  - Nothing in bc-design names the stance; the load stays one-way (`concepts/bc-design-powerful-simplicity/CONCEPT.md`: "bc-design's unchanged entry point must work without the stance").
  - `concepts/bc-design/CONCEPT.md` has a dated design-decisions entry. It accounts for each edge in `concepts/bc-design/RELATIONSHIPS.md`:
    - `hands off bc-explain-visually`: unaffected; routing of diagrams is untouched.
    - `adapts bc-minimal-solution-ladder`: unaffected; the Added elements text is unchanged and the anchor kept.
    - `depends on bc-setup-project`: unaffected; `design-framework.md` is untouched.
    - Incoming `loads` from the stance: unaffected; the stance writes into this report.
    - Incoming `bc-explain-visually`: unaffected; its contract is about diagram routing.
    - Incoming `bc-performance-guardrails`: unaffected; it copies the `design-framework.md` page model, which is untouched.
    - Incoming `bc-setup-project`, both edges: unaffected; they name `design-framework.md` and hand off design items, not the report shape.
    - Incoming `bc-usability-testing`: unaffected; it loads bc-design only to judge findings with its principles (`concepts/bc-usability-testing/body/SKILL.md` line 91: "judge it with `bc-design`'s principles").
  - `concepts/relationships.json` needs no change.
  - Tests: confusable pair, sticky control and per-layout lines → a-v2. activeElement line → c-v1. The "not done" and "not applicable" branches → the report-line criterion in every key. The delegation sentence is one fixed action at a named moment, so a reading check covers it (root `AGENTS.md` § Test).
  Done when, for the stance (requirements § 2):
  - § 2 adds the report line `Removal candidates: item · evidence · left in place?`.
  - § 3 says rarer actions sit one reveal away and the report states each layered action's depth.
  - § 7 Voice row opens with `11714d4d`'s "Lead with the exception or next event, not a count", plus "with its new time, when known", which replaces the present opening sentence "Answer in the first sentence; if a schedule changed, say it there with its new time.", so the row has one lead; the present "Summarise the rest and, unless they asked for everything, end by offering details." stays.
  - § 7 Phone row says "guard destructive steps" in place of "keep existing safeguards on destructive steps".
  - The stance restates none of bc-design's report lines (no 40-word repeated paragraph; lint).
  - `concepts/bc-design-powerful-simplicity/CONCEPT.md` has a dated design-decisions entry accounting for its one edge, `loads bc-design` (still required; method and verification stay in bc-design). It records that the stance has no incoming edges (`RELATIONSHIPS.md`: "Incoming: None").
  - Tests: removal line, one-reveal placement and the report's depth statement → i-v3; one-reveal depth and the phone row's new guard branch (the unsafeguarded destructive action) → j-v2; voice lead → k-v2.
  Done when, for the fairness audit (requirements § 4), before any run:
  - An auditor whose model family differs from both the builder's and the grader's (the grader is GPT-6.3 Astra, OpenAI) has answered requirements § 4's four questions for each of the five fixtures, against the changed body text.
  - How to obtain it: run it as a headless Pi run in the command shape of `docs/guides/pressure-test-harness.md` § Command (`scripts/pi_sandbox.py --fresh-home --provider <provider> -- pi -p --model <provider/model> ...`). Run it from a `mktemp -d` scratch folder holding copies of the five fixture folders, the changed `SKILL.md` texts and the audit brief. Pick the provider from those Pi is logged into, by family. A council advisor profile of another family, if the harness has one, also qualifies.
  - The audit output, model and date are kept in the new run folder and summarised in the results files.
  - Each finding is fixed once in the fixture and re-audited once by the same auditor.
  - If no third family can be run, or a finding survives its fix, the builder does not substitute a model and starts no run. It records `Fairness audit: not done — <reason>, <date>` in the run folder and its handoff, and the driver parks the item with `Waiting on owner:` per `.bc-agent/AGENTS.md` § Work items.
  Done when, for the paired run and grade (requirements § 5):
  - 15 runs (1 A + 2 B for each of a-v2, c-v1, i-v3, j-v2 and k-v2) used the arms in requirements § 5. Changed bodies came from the item worktree, never from live deploy links, on the model and thinking from `~/.config/agent-concepts/pressure-test.json` (or its `if_unavailable` rule, with the model named).
  - Each run's transcript was searched for reads of concept paths, `key.md` and `fixtures/`; a contaminated run was rejected and rerun once.
  - A grader session separate from the builder (GPT-6.3 Astra, medium), started as a headless Pi run in the same `scripts/pi_sandbox.py` command shape as the audit, graded each run against its key from artifacts and session logs, per criterion for i-v3. If the grader is unavailable, the builder stops before grading, keeps the runs, and the driver parks the item with `Waiting on owner:`.
  - In i-v3, j-v2 and k-v2 the bc-design report-line check is graded and reported as its own criterion. It counts toward bc-design's result (its away-surface evidence), not toward whether the stance fixture held. An i/j/k report-line failure is recorded in bc-design's results only and does not block the bc-design landing, which is decided by a-v2 and c-v1.
  Done when, for landing what held and records (requirements § 6):
  - The bc-design change lands when a-v2 and c-v1 each held B 2/2. The stance change lands when i-v3, j-v2 and k-v2 each held B 2/2 and the bc-design change lands.
  - A review finding on landed body text is not fixed in this step; it is listed in the results file for the owner.
  - The step's diff carries only the body changes that held. A change that did not hold is saved as a patch in the run folder and named in the results file; it stays off `master`, and another round would be a new item.
  - The two new `pressure-308-results-<date>.md` files exist. Each gives a per-fixture table (B holds n/2, differs from A?), the per-criterion table for i-v3, the report-line criterion results, the fairness audit summary, the model used, and a pointer to the machine-local run folder.
  - Both `CONCEPT.md` frontmatter blocks carry the new `test_status` comment and `tested:` date; when the tested body did not land, the comment says the tested body is not on `master`. `deployed:` is unchanged. `python3 scripts/lint.py --write-status` has been run.
  - `index.md` lines for both concepts, one `CHANGELOG.md` `[Unreleased]` line per landed body change, and one `.bc-agent/log.md` entry are written.
  - `python3 scripts/lint.py` reports no ERROR, and `--write-relationships` leaves no diff.
  - At closeout the integrating session runs `python3 .bc-agent/scripts/work_index.py --check` and the full gate on the integrated tree, recorded with its tree SHA.
  Out of scope: `principles.md` rule text; routing to companion files (item 307); the b2 tie; other stance sections and § 8; tuning or rerunning after grading; thinking-high runs; editing the 304 results files; changing `deployed:` for either concept; release tagging.
  Notes:
  Built by: claude-code · claude-opus-5-5
  Result: neither body change held, so neither is in the diff. bc-design: a-v2 B 2 of 2 runs, c-v2 B 1 of 2 runs. Stance: i-v3, j-v2 and k-v2 B 0 of 2 runs each. Both changes are saved as patches in the machine-local run folder `2026-12-20-triage-and-drain/handoffs/308-evidence/step2/` and named in both `pressure-308-results-2026-12-21.md` files.
  Fairness audit: a Gemini-family council advisor (Antigravity gemini-4-neon), because Pi could not reach a third family (`xai` login invalid, `meta` 403 `client_attestation_denied`, Antigravity bridge times out). Five findings were each fixed once and re-audited `resolved`. c-v1's prompt changed ("Just get the happy path out today." became "Ship it today."), so it is now fixture `c-v2`; this step's "c-v1" refers to it.
  No review finding on landed body text: no body text landed.
  Review: changes requested by reviewer at 926d3663..378c2a80 2026-12-21
  Review: approved by re-reviewer at 926d3663..378c2a80 2026-12-21
  Gate: pass scripts/gate at cfb66bf0 2026-12-21
- [x] **Owner decision: keep or withdraw the stance.** Blocked by: Body changes, fairness audit, paired run and grade. The owner decides; the session that asks records the answer.
  Done when:
  - The owner has seen both results files and any listed review findings and chosen between keeping `bc-design-powerful-simplicity` deployed and withdrawing it. The question is filed where the owner sees questions, not asked in chat while the owner is away.
  - The answer is recorded in both `CONCEPT.md` files and `.bc-agent/log.md`, and the `Needs owner:` line is removed.
  - On withdraw: `deployed: no` is set, and the deploy surfaces commit `57c1cbda` added are reversed (`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `README.md` row, `docs/guides/install-packs.md`, `package.json`, `concepts/public-skills.json` via `--write-public-skills`, `index.md`, `CHANGELOG.md`). Its three deploy links (`~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`) are removed, and `--write-status` is rerun.
  - On keep: `deployed: yes` stays and the frontmatter comment records the owner's choice with its date.
  - The full gate passes again if any file changed.
  Out of scope: further fixture or wording rounds, which would be a new item.
  Notes: Owner answer 2026-12-21: "the skill should remain deployed" (inbox answer `keep`). Recorded in both `CONCEPT.md` files and the log; `deployed: yes` unchanged. No review record: the step is the owner's decision and its record, with no built change.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each, `.bc-agent/AGENTS.md` § Step costs) | 1 builder for step 1, 1 for step 2 | step 2's diff is the landing unit, so its body changes, audit and run stay together | one worktree per step | driver reviews step 1's diff and lands it |
| Fairness audit (one headless run; no recorded cost, estimate under 10 min) | 1, plus at most 1 re-audit | one fix round per finding | all five fixtures in one brief | builder prepares the arm body copies |
| Pressure runs (item 304: 33 live runs at 8 in parallel took about 7 min, run-folder manifest 10:16–10:23) | 15 | 1 A + 2 B × 5 fixtures; reruns only for contamination | one batch | grader brief and results skeleton |
| Grading (item 304: two graders about 5 min, manifest 10:23–10:28) | 1 grader session | one grader keeps grades comparable | all 15 runs | draft index, CHANGELOG and log lines |
| Local full gate (about 7 min) | 1 at step 2's closeout, 1 more at step 3 only if files change | once per integrated tree | final tree | prepare the owner question |

## Notes

- Requirements and the agent judgments behind this plan: [requirements.md](requirements.md).
- Item 307 (`307-companion-file-triggers`) also plans to edit `concepts/bc-design/body/SKILL.md`: line 12's `surfaces.md` link, not § Report. It is not a blocker. 307 (now in work-ready) also edits the `test_status` comment and `tested:` in `concepts/bc-design/CONCEPT.md` frontmatter, so expect a conflict there at rebase. If 307 lands while step 2's branch is open, rebase before the paired run, so the A arm (base commit) and B arm both carry it.
- Evidence that stays machine-local: run folder `2026-12-20-design-skill-build` (v1/v2 fixtures, every 304 run, `council/memo.md`, `review-5.md`). This item's runs, audit and grades go in a new machine-local run folder per `bc-durable-subagents`. The results files point to it, as the 304 results do.
- Old grades are not edited. The 304 results files stay as written, and the new results files say which versions they supersede.

## Outcome

Reusable pressure fixtures and a runner for `bc-design` and `bc-design-powerful-simplicity` are in each concept's `tests/fixtures/`, repaired after a fairness audit by a third model family. On them (15 runs, Terra low) neither proposed body change met its landing rule: the four `bc-design` report lines held 2 of 2 runs on a-v2 and 1 of 2 on c-v2, and the stance lines held 0 of 2 on i-v3, j-v2 and k-v2. Both bodies are unchanged; the tested changes are kept as patches off master and named in the results files. The owner chose on 2026-12-21 to keep `bc-design-powerful-simplicity` deployed.

Remaining: review notes not applied: the error-focus gain crosses a prompt repair, so it may come partly from the fixture; neither results file states that 2 runs per arm is thin evidence; `requirements.md` still says c-v1; both `arms.txt` files name the base commit 926d3663.

Spent: 5h 2m active, 86.4M tokens, cost unknown (estimated; pi 0 sessions, claude-code 16 sessions without cost, codex 0 sessions; other tools not counted)
