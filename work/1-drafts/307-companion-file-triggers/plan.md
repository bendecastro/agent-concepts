# Name the moment for every must-follow companion file

Why: entry files link companion files with "see X" or "as relevant", so agents skip files whose rules they must follow. Pressure runs for item 304 showed this: `bc-design` agents never opened `principles.md` ("as relevant") and missed every rule in it, while the companion links that named a moment were read. A survey on 2026-12-20 found 41 such weak links among 160 (see [survey-2026-12-20.md](survey-2026-12-20.md)). The authoring guidance says "loaded only when needed" but never says to name when.
Done when: `bc-prompting-agents` (and the progressive-disclosure line in `AGENTS.md`) say to link a must-follow companion with its moment ("Before X, read Y"), and the weak links in the skills real work depends on name their moment. The before/after pressure evidence is the replay in 302-review-loop-stop-on-weaker-models, which tests the same failure (a reader who skips a linked companion file, there `review-loops.md`); the rewritten links get a reading check.
Stage: next
Blocked by: 302-review-loop-stop-on-weaker-models
Kind: tests
Source: item 304 pressure runs; scout survey 2026-12-20
Who else runs this: a stranger's web-app repo using `bc-tdd` (the agent now opens `mocking.md` before choosing test doubles); a CLI tool repo running `bc-ready-to-done` (the reviewer packet now loads `review-contract.md` when review tiers are assigned).

## Priority (owner, 2026-12-20: fix the ones real work depends on; teach and Obsidian are unimportant)

- **Fix:** `bc-ready-to-done` (`review-contract.md`, 2 links), `bc-tdd` (`tests.md`, `mocking.md`), `bc-security-audit` (`VALIDATION-AND-REPORTING.md`), `bc-work-sync` (`PLAN.md`), `bc-design` (`surfaces.md`; `principles.md` is fixed in item 304), `bc-usability-testing` (`lab.md`).
- **Skip:** `bc-seo` (owner, 2026-12-20), `bc-teach`, `bc-obsidian-markdown`, `bc-obsidian-bases`, `bc-json-canvas`.
- **No lint check:** the survey's simple pattern flagged 52% false alarms and missed the real `bc-design` case.

Note (council, 2026-12-20): routing is half the fix. In item 304's final runs every agent read `principles.md` and still skipped checks that had no required report line; item 308 adds those lines for `bc-design`.

## Steps

- [ ] Add the authoring rule to `bc-prompting-agents` and point the `AGENTS.md` progressive-disclosure line at it.
- [ ] Rewrite the weak links in the "Fix" list using the survey's suggested triggers, checking each against the skill's workflow.
- [ ] Cite the 302-review-loop-stop-on-weaker-models replay as the before/after evidence, and do a reading check of each rewritten link (each is one mechanical sentence: "Before X, read Y"). If that replay shows no difference between its unchanged and candidate arms, pressure-test `bc-tdd` (`mocking.md` trigger) before and after instead. (Owner triage, 2026-12-20: a second pressure test of the same failure was dropped.)

## Outcome

<Filled when the item is finished or dropped.>
