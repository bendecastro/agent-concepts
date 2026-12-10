# Kernel rules that fit any project

Why: The kernel is injected into every session of every user, and three of its rules are sized for this repository: workers and reviewers "never run the full suite or full gate, even when a project page says to"; storage safety names pytest `--basetemp`, `mktemp -d`, `/tmp/` and a footprint scan after every test run; and it tells the agent to "proactively ask whether to push" after local-only work.
Done when: the three rules are reworded within the kernel's line cap so that a small project's full suite may be the targeted check and a project's own assignment wins, scratch safety is stated as an outcome with the pytest and Unix specifics moved to `bc-safe-runs`, and the push question is asked only when publishing is part of the request; the same full-suite wording is aligned in `bc-safe-runs` and the `bc-durable-subagents` packet; pressure tests hold the hard cores (no duplicated expensive runs, no publishing without consent, cleaned scratch).
Stage: now
Blocked by: nothing
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group B; discipline findings 1 to 4, orchestration finding 5
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a ten-test CLI library (the full suite is the cheapest meaningful check, yet workers may not run it); a Windows or Perforce shop (no `mktemp`, no `/tmp`); a local-only notes repository (asked about pushing after every commit).

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **Full-suite rule.** Kernel Verification: avoid duplicating expensive full runs, the integrating session normally runs them once per integrated tree; follow the project's explicit assignment, and run the whole suite when it is the smallest adequate check, saying so. Align `bc-safe-runs` (`never run the full suite`) and the worker packet in `bc-durable-subagents`.
- [ ] **Storage safety.** Keep: tests clean up what they create, scratch is isolated and deleted, a small shared temp disk is never the build target. Move `--basetemp`, `mktemp -d` and the footprint comparison to `bc-safe-runs` as its defaults; footprint check when cleanup is uncertain, parallel or large.
- [ ] **Publishing question.** Keep the consent and policy boundary word for word. Replace the proactive ask with: ask when publishing is part of the requested outcome or clearly useful now; otherwise report that the work stayed local.
- [ ] **Objection rule.** Keep "make the case, then stop" (tested 0/3 to 3/3). Add only: independent, undisputed work may continue while the disputed part waits.
- [ ] **Tests.** Rerun the kernel's full-suite, storage and publish scenarios on the stranger model with the new wording; add an away fixture (ten-test library whose project page assigns the suite to workers) and a judgment fixture (expensive suite, parallel workers: default must still hold). Stay within the kernel line cap.

## Outcome

<Filled when the item is finished or dropped.>
