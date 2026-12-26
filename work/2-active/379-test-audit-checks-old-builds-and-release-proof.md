# The test audit checks for old builds and unenforced release checks

Why: `bc-audit-tests-and-ci` can call a check fresh although it tested a program built from older code, and can move a slow check to "before a release" although nothing makes the release run it.
Done when: the skill carries only those of the council's edits that beat today's text in paired runs, in at most 150 added words, and no earlier behaviour got worse. No change is a valid result.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Kind: concept
Source: owner
Planned: advisor council 2026-12-26
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: an audit that trusts a stale build or an unenforced release check → up to three sentences in one file, two duplicate sentences cut
State model: none, instruction text only
Plan review: advisor council 2026-12-26 (Claude, GPT and Gemini, two passes) judged the wording; the paired runs below decide what stays
Who else runs this: any team that reuses builds between checks, or runs its slowest checks only before a release.

## Evidence

From one browser-extension project with a native helper, 2026-12-26, after item `362-test-audit-learns-from-moving-slow-checks` landed.

- With a planted fault, 405 tests passed on programs built from older code: the runner copied files with their dates, the switched files were older than the build, and the build tool rebuilt nothing. No false pass in normal use is recorded.
- One kind of release bypassed the long checks that had been moved to release only. Found in the code, not as an escape.
- Tool installs took a median 77.5 s of every CI run; a list of the slowest test files does not show them.

## Council result

All edits are in `concepts/bc-audit-tests-and-ci/body/SKILL.md`.

1. **Old builds** (all three advisors). At the end of §1 Evidence freshness, add: “Where a check or proposal reuses a build, image or installed copy, trace whether a source change, including a switch to older files, reaches the tested artifact. Why: tests can pass on old code.”
2. **A release check something enforces** (two alone, all three after the second pass). In §2, after “Why: a replacement can pass by checking its own setup.”, add: “Before proposing **before a release** or a shorter CI, cite what makes every kind of release or deploy run the full check; if nothing does, propose closing that first. Why: an unenforced check protects nothing.”
3. **Time for whole stages** (two for, one against). In §1 Cost, replace “For the slowest files, cite phase times for waiting, building, setup and testing.” with: “For the slowest stages and files, cite phase times for waiting, setup (installs included), building and testing.”
4. **Cuts, judged apart from the additions.** “Do not loosen an owner-chosen limit in the audit.” (all three) and “A timeout isn’t a measured wait.” (two of three). Keep “Rushing is not a pick.”

Rejected: whether a planted trigger fired and was watched long enough (new test code, for `bc-tdd` and review); setup and contention of split tests (planning); identical rewrites that force rebuilds (cost in one project); the two edits item 362 dropped.

## Testing

Two small sample projects, neither a browser project nor tied to a machine pool, each with a harmless twin where current practice is right. Grading rows are written before the first run; each edit has its own row. Same prompt, model and thinking for every text; three runs per project and text; reports shuffled and labels hidden before grading.

- An edit stays only if its rows beat today's text. A tie drops it.
- No other row may do worse, including the twins, the item 362 rows and the adding up of short sleeps.
- A cut stays only if every row that relies on the sentence holds without it.
- If the surviving text was not itself tested, run it three times per project.

## Steps

- [ ] **Apply the edits that make a difference.** Blocked by: nothing. Build the sample projects, measure today's text, then the edited texts, and keep only what the rule above allows. Done when: the skill carries the surviving edits, the scenarios and all counts are in the concept's `tests/`, and an independent reviewer approves.
