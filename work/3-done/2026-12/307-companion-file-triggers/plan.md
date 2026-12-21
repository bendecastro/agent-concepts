# Name the moment for every must-follow companion file

Why: entry files link companion files with "see X" or "as relevant", so agents skip files whose rules they must follow. Pressure runs for item 304 showed this: `bc-design` agents never opened `principles.md` ("as relevant") and missed every rule in it, while the companion links that named a moment were read. A survey on 2026-12-20 found 41 such weak links among 160 (see [survey-2026-12-20.md](survey-2026-12-20.md)). The authoring guidance says "loaded only when needed" but never says to name when.
Done when: `bc-prompting-agents` (and the progressive-disclosure line in `AGENTS.md`) say to link a must-follow companion with its moment ("Before X, read Y"), and the weak links in the skills real work depends on name their moment. The before/after pressure evidence is the replay in 302-review-loop-stop-on-weaker-models, which tests the same failure (a reader who skips a linked companion file, there `review-loops.md`); the rewritten links get a reading check.
Stage: next
Blocked by: nothing
Rounds: 2 blocking reviews, 0 replans
Kind: tests
Source: item 304 pressure runs; scout survey 2026-12-20
Who else runs this: a stranger's web-app repo using `bc-tdd` (the agent opens `mocking.md` before choosing a test double, so an HTTP fake is shaped per operation); a CLI tool repo running `bc-ready-to-done` (the driver reads `review-contract.md` § Review tiers when recording a tier, so a diff touching the CLI's public interface gets tier 2).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Weight: readers skip companion files linked "see X" or "as relevant" and miss their rules (item 304 runs, item 302 incident) → one sentence added to an existing `bc-prompting-agents` bullet, one clause in `AGENTS.md`, eight one-sentence link rewrites; no new block, no lint check (owner), no new pressure test unless 302's replay shows no difference.
State model: none, the change edits Markdown instructions only; no state is shared across writers, time, versions or machines.
Plan review: reviewer subagent (Claude Opus 5.5), approved 2026-12-20; its non-blocking notes applied

## Priority (owner, 2026-12-20: fix the ones real work depends on; teach and Obsidian are unimportant)

- **Fix:** `bc-ready-to-done` (`review-contract.md`, 2 links), `bc-tdd` (`tests.md`, `mocking.md`), `bc-security-audit` (`VALIDATION-AND-REPORTING.md`), `bc-work-sync` (`PLAN.md`), `bc-design` (`surfaces.md`; `principles.md` is fixed in item 304), `bc-usability-testing` (`lab.md`).
- **Skip:** `bc-seo` (owner, 2026-12-20), `bc-teach`, `bc-obsidian-markdown`, `bc-obsidian-bases`, `bc-json-canvas`.
- **No lint check:** the survey's simple pattern flagged 52% false alarms and missed the real `bc-design` case.

Note (council, 2026-12-20): routing is half the fix. In item 304's final runs every agent read `principles.md` and still skipped checks that had no required report line; item 308 adds those lines for `bc-design`.

Requirements, the verified link table and the edge review: [requirements.md](requirements.md).

## Steps

- [x] **Authoring rule in `bc-prompting-agents` and the `AGENTS.md` pointer.** Blocked by: nothing. User stories: 2, 3.
  - Append one sentence and its why to the **Context economy** bullet in `concepts/bc-prompting-agents/body/SKILL.md` § First: choose the altitude (requirements § The authoring rule). Its example names no other public skill. In root `AGENTS.md` § Implement/Update, extend "a lean entry file linking to format/reference files loaded only when needed" with "each linked with the moment to read it (see `bc-prompting-agents`, Context economy)".
  - Records: `concepts/bc-prompting-agents/CONCEPT.md` § Design decisions (one line: why moments, citing item 304 runs and [survey-2026-12-20.md](survey-2026-12-20.md)) and § Provenance; § Tests and the frontmatter `test_status` comment name `tests/reading-check-companion-moment-<build-date>.md`, `tested:` set to the build date, `test_status` stays `partial`.
  - Done when: the sentence and pointer are in place; the reading-check file exists and passes; `rg` over `concepts/*/body` shows no second home for the rule; `python3 scripts/lint.py` adds no ERROR or WARN line absent from a `python3 scripts/lint.py` output saved at build start.
  - Out of scope: a new block or section; a lint check (owner, 2026-12-20); rewording other Context economy text; links in any concept body.
  Notes:
  Review: changes requested by reviewer at 16720807..960d769a 2026-12-21
  Review: approved by re-reviewer at 16720807..960d769a 2026-12-21
- [x] **Name the moment on the eight links of the fix list.** Blocked by: Authoring rule in `bc-prompting-agents` and the `AGENTS.md` pointer. User stories: 1.
  - Rewrite L1–L8 in requirements § Verified link table, locating each by its quoted current text, using the proposed moment (L7 must avoid the phrase "before planning"; L8 moves to the top of § 1). Each linked anchor must exist.
  - Records per concept (`bc-ready-to-done`, `bc-tdd`, `bc-security-audit`, `bc-work-sync`, `bc-design`, `bc-usability-testing`): one reading-check file `concepts/<concept>/tests/reading-check-companion-moment-<build-date>.md` covering that concept's rewritten links; a line in `CONCEPT.md` § Tests naming it; the frontmatter `test_status` comment gains the reading-check note and `tested:` the build date, with `test_status` values unchanged (`partial` for ready-to-done, tdd, work-sync and design; `pass` for security-audit and usability-testing, following the reading-check precedent in `bc-usability-testing`'s frontmatter).
  - Done when: all eight links name their moment; six reading-check files exist and pass; no other line in those bodies changed; `relationships.json` is untouched and `python3 scripts/lint.py` adds no ERROR or WARN line absent from a `python3 scripts/lint.py` output saved at build start.
  - Out of scope: the survey's other rows (`roles.md`, `bc-seo`, `bc-teach`, Obsidian, canvas); companion file contents; already-triggered links (`bc-tdd` lines 88 and 92, `bc-security-audit` line 96, `bc-ready-to-done` lines 38 and 165, `bc-design` lines 22, 24 and 26); `bc-design` § Report (item 308).
  Notes:
  Review: changes requested by reviewer at 16720807..960d769a 2026-12-21
  Review: approved by re-reviewer at 16720807..960d769a 2026-12-21
  For the closeout commit: the two links in `concepts/bc-prompting-agents/CONCEPT.md` to this item's `survey-2026-12-20.md` must be repointed to the item's done path when it moves.
- [x] **Before/after evidence, then the shared records.** Blocked by: Name the moment on the eight links of the fix list. User stories: 1, 2.
  - Read 302's filed replay results under `concepts/bc-code-review/tests/`. If its candidate arm differs from its unchanged arm on reading `review-loops.md`, cite that result in `bc-prompting-agents` `CONCEPT.md` § Tests as this item's before/after evidence. If the two arms do not differ, run the fallback pressure test in requirements § Testing decisions on the private configuration's model (if that model is unavailable, park the item with `Waiting on owner:` rather than substitute), file scenario and results under `concepts/bc-tdd/tests/`, and record them in `bc-tdd` `CONCEPT.md` and frontmatter.
  - Shared records: run `python3 scripts/lint.py --write-status`; one `.bc-agent/log.md` entry (`## [<build-date>] implement | companion files name their moment`); one `CHANGELOG.md` `[Unreleased]` › `### Changed` line. `index.md` summaries do not change.
  - Done when: the evidence is cited, or the fallback ran with results filed; if the fallback's candidate does not beat the current text, the item is not closed and gets `Replanning:`; `docs/status.md` is regenerated and `python3 scripts/lint.py` exits 0.
  - Out of scope: re-running 302's replay; tuning `bc-code-review`; any pressure test other than the fallback.
  Notes: evidence filed; bar unmet; closed by owner decision 2026-12-21 (see Replan notes).
  Review: changes requested by reviewer at d780fa53..dd6ffd10 2026-12-21
  Review: approved by re-reviewer at d780fa53..dd6ffd10 2026-12-21
  Gate: pass scripts/gate at cfb66bf0 2026-12-21

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs), only if 302 shows no difference | 8 (2 fixtures × unchanged/candidate × 2) | Two runs per arm separate a held rule from chance; the away fixture is the root `AGENTS.md` Test rule | All eight launched together on frozen candidate text | Write the six reading checks and the CONCEPT.md lines |
| Review round (1–3 min each) | 1 | One combined review of all three steps: AGENTS.md § Test "Batch small items" | Steps 1–3 in one diff | none |
| Local full gate (about 7 min) | 1, by the integrating session | Once on the integrated tree | Shared with any other items landing in the same batch | Prepare the closeout and `Spent:` line |

## Replan notes

### 2026-12-21

Drain `2026-12-20-triage-and-drain` landed steps 1 and 2 (the authoring sentence and eight link rewrites, each with a reading check). Step 3 is not done. Item 302's replay showed no difference between arms, so the fallback ran ([results](../../../concepts/bc-tdd/tests/pressure-mocking-moment-results-2026-12-21.md)): 8 runs on Terra low of the `bc-tdd` link to `mocking.md`. The API fake was shaped per operation in 0 of 4 unchanged and 0 of 4 candidate runs; `mocking.md` was read before the first test write in 3 of 4 and 4 of 4, a one-run difference two runs per cell cannot attribute to the wording. The runs point at wording in `mocking.md` and the entry file's transport example, outside this item's scope. The evidence was reviewed on its own (changes requested by reviewer, then approved by re-reviewer, 2026-12-21) and is filed; this step's own review has not happened because the step did not meet its bar.

Owner decision 2026-12-21 (inbox answer `1`, the recommended option): keep the landed rewrites and the authoring rule on their reading checks and close the item, recording that the pressure test showed no effect on outcomes. Step 3 is ticked as closed by that decision, not as evidence that held. The question as filed: keep the landed rewrites on their reading checks and close (the driver's recommendation), replan toward the wording the runs point at, or revert the rewrites and the authoring sentence. Expected change after the answer: an Outcome and a move to done, new requirements and steps, or a revert.

## Notes

- Blocker cleared (agent judgment, drain 2026-12-20-triage-and-drain, 2026-12-21): this item waited on `302-review-loop-stop-on-weaker-models` only for its replay results. Those are filed (`concepts/bc-code-review/tests/pressure-review-loop-routing-results-2026-12-20.md`) although 302 itself is parked for the owner with its bar unmet. They show no difference between the unchanged and candidate arms on reading `review-loops.md`, on either model, so the last step's fallback pressure test applies. Note for that step: in 302's runs Haiku 5.5 low never read the companion file even when the link named its moment.
- Slicing (agent judgment, 2026-12-20): one batch step for the eight links, not one step per concept. Each rewrite is one sentence and each concept's records are listed in the step; six steps would add six ticks, reviews and gates for eight sentences. Root `AGENTS.md` § Test: "When several ready items are each small … build them in one run and land them together". The rule goes first so the rewrites follow its wording.
- The three steps land together: the concepts are deployed by symlink, so nothing lands before step 3 has settled the evidence (root `AGENTS.md` Test rule).
- Survey drift found while planning (agent judgment, 2026-12-20): the `bc-design` `principles.md` row is already fixed by item 304; `bc-tdd` lines 88 and 92 already trigger the anchored sections of `tests.md` and `mocking.md`, which is why the fallback grades a rule only `mocking.md`'s opening holds; the survey's L7 wording would trip the `MOMENT_OWNERS` lint warning.
- Lint baseline (2026-12-20, `5aed405c`): exit 0, 0 ERROR, 56 WARN.

## Outcome

`bc-prompting-agents` Context economy now says a companion file is linked with the moment to read it, root `AGENTS.md` points to that rule, and eight links in six skills (`bc-ready-to-done`, `bc-tdd`, `bc-security-audit`, `bc-work-sync`, `bc-design`, `bc-usability-testing`) name their moment, each with a reading check. The before/after evidence did not hold: item 302's replay showed no difference, and the fallback pressure test of the `bc-tdd` link to `mocking.md` (8 runs, Terra low) found the API fake shaped per operation in 0 of 4 runs with either wording. Closed on 2026-12-21 by the owner's decision (inbox answer `1`): the rewrites stay on their reading checks.

Remaining: the runs point at wording in `mocking.md` and the `bc-tdd` entry file's transport example as what steers the fake; not changed here.

Spent: 2h 40m active, 44M tokens, cost unknown (estimated; pi 0 sessions, claude-code 13 sessions without cost, codex 0 sessions; other tools not counted)
