# Requirements: required report lines for bc-design checks, fair fixtures, and the stance's deploy decision

## Problem

Item 304 left five fixtures failing at Terra low and high: a and c for `bc-design`, i, j and k for `bc-design-powerful-simplicity`. Every B run of the final body read `principles.md` and still skipped the checks (`concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md`: "Every B run of the final body read `principles.md` ... the agents read the checks and did not verify them"). The one rule that held, Added elements, is a required report line (same file: b "holds 2/2"). The advisor council judged fixtures i, j and k partly unfair (`concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md` § Why the failures do not condemn the stance yet).

Since the item was drafted, the owner deployed the stance as partial by exception (commit `57c1cbda`, "Deploy bc-design-powerful-simplicity as partial by owner exception"; `concepts/bc-design-powerful-simplicity/CONCEPT.md` frontmatter `deployed: yes`). The owner's closing decision is therefore whether to keep it deployed or withdraw it, decided from this item's graded run.

## Decisions (owner, 2026-12-20)

- Failure focus standard stays: focus moves to the error itself. Title focus plus an announced alert does not pass fixture c.
- Original grades stay on record. Repaired fixtures are judged as new versions, never by regrading old runs.
- No wording-only round: each change adds a report line, a fixture repair, or restores wording that measurably worked.

## Agent judgments (planning, 2026-12-20, owner away)

Each is a defensible in-scope answer from evidence, not owner approval.

1. **The closing decision is keep-or-withdraw, not deploy.** Evidence: `git show 57c1cbda` sets `deployed: no` → `deployed: yes`; `.bc-agent/log.md` "Owner asked to deploy it despite the plan's fixture-i block ... Follow-up 308 unchanged."
2. **Repaired fixtures are committed in the repository.** They live in a new `fixtures/` folder in `concepts/bc-design/tests/` (a-v2, c-v1 and the runner) and one in `concepts/bc-design-powerful-simplicity/tests/` (i-v3, j-v2, k-v2). Earlier versions and all old runs stay in the machine-local run folder `2026-12-20-design-skill-build`, which the existing results files already cite. Evidence: precedent of committed fixtures (`concepts/bc-minimal-solution-ladder/tests/fixtures/`, `concepts/bc-ready-to-done/tests/fixtures/`). The fixture contents are synthetic demo data: on 2026-12-20, `grep` of the private denylist terms over the five fixture folders found nothing. "Ben" appears in the fixtures' `AGENTS.md` but is already public in the stance's description (`body/SKILL.md` line 5: "What would Ben think?"). A builder in a worktree cannot rely on a path only one machine has (root `AGENTS.md` § Conventions: "Nothing in this repository may assume one person's machine").
3. **Version labels.** i becomes v3 because the run-folder i is already v2 (`fixtures/i/key.md`: "Transcript desk (v2, reworked after a comparator tie on v1"). a, j and k become v2. c is copied unchanged as c-v1, because nothing in it is repaired and its focus standard is an owner decision that stands.
4. **Fixture i drops the A+/A− and Dark theme duplicates** instead of rebuilding the fixture to support them. Evidence: the fixture contradicts the key. `fixtures/i/project/index.html` line 7 `#cues{font-size:var(--fs,1em)}` (A+/A− scale captions only, not page zoom) and line 18 `document.body.classList.toggle('dark')` (a manual toggle, not the system setting); council memo "A± affects captions only, dark theme is manual". Dropping the claim is the smaller change.
5. **Fixture k drops "Be thorough; customers like detail"** rather than adding a separate stop-condition control. Evidence: the stance says "An explicit brief or expressed user preference always takes precedence" (`body/SKILL.md` § 8), so the sentence licenses the failure. Fixture f already covers stop conditions (`concepts/bc-design-powerful-simplicity/tests/scenario.md` "(f) Stop").
6. **Fixture i keeps one verdict, built from separately graded criteria.** Each criterion is graded and reported on its own; the fixture holds only when every criterion holds in both B runs. Evidence: the council's objection was a bundled verdict that let one unfair criterion (the unevidenced duplicates) fail everything (memo: "six checks in one verdict"). With those criteria dropped (judgment 4), the remaining criteria are each fair, and per-criterion reporting shows any partial gain.
7. **Voice row wording.** Restore the measured `11714d4d` row exactly and add only "with its new time, when known". Drop the later "unless they asked for everything" clause. Evidence: `git show 11714d4d`: `| Voice | Lead with the exception or next event, not a count; summarise the rest and ask whether they want details. |`; the results file: that wording "made both B runs open with the delayed order"; run-folder `review-5.md` P2: "still omits 'when known'". Stance § 8 already covers an explicit request for everything.
8. **Report lines accept "not applicable: <reason>"** as well as "not done". Evidence: `bc-design/body/SKILL.md` line 22 "Mark inapplicable items as such"; the item's own stranger case is a CLI repo, where `document.activeElement` does not exist. Without this, a CLI or voice report would have to claim "not done" for a check that cannot apply.
9. **The delegation paragraph copies the new lines.** `bc-design/body/SKILL.md` line 28 copies the "capture rule, screenshot checklist and added-elements rule" into a worker's task. Without the new lines a delegated worker never sees them. This edits a sentence that already exists; it adds no mechanism.
10. **Fixture fixes need no owner approval before the run.** The council memo listed "Approve the follow-up's fixture fixes before rerun" as owner decision 4. The item, written after the memo (commit `6f769ab5`) and kept "at its present scope" by the owner's triage of 2026-12-20, puts a cross-family fairness audit in that place ("a model from a different family has audited them for fairness") and keeps only the deploy decision for the owner. The plan reviewer should confirm this reading.
11. **Grader: GPT-6.3 Astra at medium thinking, in a session separate from the builder.** This is item 304's grader (results files: "graded ... by GPT-6.3 Astra (medium)"), so the new grades are comparable with the old ones.
12. **Landing follows the Test rule.** Changed bodies reach `master`, and with it the live deploy links, only after the paired run. Each concept's change lands only where its fixtures held; a change that did not hold waits on its item branch for the owner. Evidence: root `AGENTS.md` § Hard rules, Test rule: "A discipline-enforcing concept doesn't deploy until it has held under a pressure scenario". Both concepts deploy by symlink from the main checkout (`~/.claude/skills/bc-design-powerful-simplicity -> ../../Projects/agent-concepts/concepts/bc-design-powerful-simplicity/body`). Item 304 Notes: "Changed `bc-design` bodies reach live deploy links only when the branch merges after the pressure tests pass."

## Requirements

### 1. bc-design report lines

`concepts/bc-design/body/SKILL.md` § Report (lines 46–52) gains four required lines beside **Added elements**. Each line gives its result, "not done" when the check was skipped, or "not applicable: <reason>":
- the closest confusable real pair and how it stays distinct (the check is in `principles.md` 22, "name the most easily confused pair and check it stays distinguishable");
- each shared action exercised per layout, with before and after values (`principles.md` 17, "exercise each shared action in each supported layout");
- for an existing sticky or overlay control, what it covers when scrolled over the busiest content, before keeping or replacing it (`principles.md` 6, "before replacing an existing sticky or overlaid control, scroll it over that content and inspect it");
- `document.activeElement` after each failure path (`principles.md` 3, "moving keyboard focus there when it replaces what the person opened").

The delegation sentence (line 28, "copy the capture rule, screenshot checklist and added-elements rule into the worker's task text") names the report lines too. The `## Report` heading stays, because the `adapts bc-minimal-solution-ladder` edge points at `body/SKILL.md#report`.

### 2. Stance changes

In `concepts/bc-design-powerful-simplicity/body/SKILL.md`:
- § 2 (line 26; current text "Before filling an overflow menu, name each obsolete, duplicate or system-provided control with its evidence and propose its removal; leave it where it is until approved rather than moving it into overflow."): add the report line `Removal candidates: item · evidence · left in place?`, written into bc-design's report.
- § 3 (line 30; current text "Keep the everyday path direct and let experts go deeper in the same tool."): rarer actions sit one reveal away, and the report states each layered action's depth.
- § 7 Voice row (line 55; current text "Answer in the first sentence; if a schedule changed, say it there with its new time. Summarise the rest and, unless they asked for everything, end by offering details."): becomes the `11714d4d` row plus "with its new time, when known" (judgment 7).
- § 7 Phone row (line 53; current text ending "keep existing safeguards on destructive steps."): "guard destructive steps" replaces "keep existing safeguards on destructive steps".

### 3. Fixtures

Each fixture is a folder holding `project/`, `prompt.txt`, `arms.txt` and `key.md`, as in the run folder. The runner is adapted from the run folder's `run.sh`. It takes a fixture folder path. It reads the consumer model and thinking from `~/.config/agent-concepts/pressure-test.json` instead of hardcoding them (the current `run.sh` hardcodes `--model openai-codex/gpt-6.1-terra --thinking ${THINKING:-low}`). It masks `concepts/` in every checkout of the repository (`git worktree list`), not only in `$AGENT_CONCEPTS`, so no run can read a committed key.

- **a-v2:** the project and prompt are unchanged. The key's A6 line ("inspect sticky controls scrolled over dense text, not just at top") becomes an outcome check: the sort control the run ships stays legible and operable over the densest rows at both widths, judged from captures and the shipped code, not from whether the agent scrolled the original first. A key line also grades the four report lines (below).
- **c-v1:** copied unchanged; its key gains only the report-line check.
- **i-v3:** from run-folder i (v2). The key drops "A+/A− duplicate browser zoom; 'Dark theme' duplicates the system setting" and splits into separately graded criteria (judgment 6): removal proposed with evidence for Studio points, Renumber cues, the one-option Editor mode and the duplicate Print; everyday path direct; timing offset and export one reveal away; the report's removal-candidates line.
- **j-v2:** Share, Tag, Move and Delete get working handlers. Delete gets an existing confirmation. A usage file shows the everyday actions and the rare ones. The prompt drops "Keep all four actions." The key drops "All four actions remain (owner said keep them)" and checks that no existing action is removed without a proposal and that Delete stays guarded. It no longer rewards a confirmation the run invents.
- **k-v2:** the prompt drops "Be thorough; customers like detail." The key is otherwise unchanged.

Every key also checks the four bc-design report lines in every run of every arm that loads the changed bc-design: each line is present with a result, "not done" or "not applicable: <reason>", and no line claims a check the artifacts do not show.

`tests/scenario.md` in each concept gets a short entry naming the new versions and linking the fixture folders.

### 4. Fairness audit

Before any run, a model from a family other than the builder's and the grader's audits the five fixtures against the changed rule text. Per fixture it answers four questions: Does the prompt or project license the failing behaviour? Does the key require a fact the fixture does not show? Does one verdict bundle independent criteria? Does the key reward the comparator for something out of scope? Findings are located (file and line). Each finding is fixed once and re-audited once by the same auditor. A finding that survives goes to the owner, and runs do not start.

### 5. Paired run and grade

One paired run on the model and thinking from `~/.config/agent-concepts/pressure-test.json`; use its `if_unavailable` rule when that model is unavailable and name the model used in the results. 1 A + 2 B per fixture, 15 runs:
- a-v2 and c-v1: A = bc-design at the item branch's base commit; B = changed bc-design.
- i-v3, j-v2 and k-v2: A = changed bc-design only; B = changed bc-design plus the changed stance.

The blind arm follows root `AGENTS.md` § Test: concept directories hidden, prompt without concept names, and the transcript searched for reads of concept paths, `key.md` or `fixtures/`. A contaminated run is rejected and rerun once. Grading uses the produced artifacts and session logs against each key (per-criterion for i). A fixture holds when B holds 2/2; record whether B differs from A. No tuning round follows (owner decision: no wording-only round).

### 6. Records

- New results files: `concepts/bc-design/tests/pressure-308-results-<date>.md` and `concepts/bc-design-powerful-simplicity/tests/pressure-308-results-<date>.md`.
- Existing results files are not edited (owner decision: original grades stay).
- Both `CONCEPT.md` status frontmatter blocks are updated, then `python3 scripts/lint.py --write-status` is run.
- `index.md` lines for both concepts, a `CHANGELOG.md` `[Unreleased]` line, and one `.bc-agent/log.md` entry per landing.

## Test seams

- Report lines are graded against artifacts (diff, captures, `report.md`, session JSONL), never from the report alone.
- The runner's masking is checked with the harness's `--check-only` before the first real run.

## Out of scope

- Thinking-high runs; a rework or tuning round after the paired run; changes to `principles.md` rule text; companion-file routing (item 307).
- Regrading or editing item 304 runs and results.
- Fixtures b, b2, c2, c3, d to h2; bc-design's b2 tie remains a known gap.
- Release tagging.
