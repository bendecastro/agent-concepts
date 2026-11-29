# Lint reads an active item's Outcome links from the folder it will land in

Why: an item's `## Outcome` must link relative to `work/3-done/<YYYY-MM>/`, where it will live once done, so while it sits in `work/2-active/` lint reports every Outcome link as a broken-link ERROR. Workers stop to ask about it (078) and every worker packet has to carry an exception.
Done when: an item in `work/2-active/` whose `## Outcome` links resolve from `work/3-done/<current month>/` gets no lint error for them, a link that resolves from neither place still errors, and links elsewhere in the item are checked as today.
Stage: now
Blocked by: nothing
Kind: tooling
Source: self-improve report 2026-11-29 (agents release 0.6.0 session), proposal 3
Dependencies: none new
Planned: parent 2026-11-29
Ready for agent: yes

## Requirements

- In `scripts/lint.py`'s relative-link check, for files under `work/2-active/` (and `work/1-planned/` if the same rule applies there), a link inside the `## Outcome` section (up to the next `## ` heading) is accepted if it resolves from the item's own folder or from `work/3-done/<YYYY-MM>/` for the current month; one level of done subfolder is enough. Other sections keep today's check.
- If a doc (`.bc-agent/AGENTS.md`, the work README notes or the scaffold's rules) tells agents to expect these errors, update that sentence.
- Tests (bc-tdd): targeted pytest in the lint tests covering accepted Outcome link, still-broken Outcome link, and a non-Outcome link that resolves only from done (must still error). Watch them fail first.
- Out of scope: changing where Outcome links point, the scaffold lint shipped to other projects (unless it shares this code; then say so and stop to ask).

## Steps

- [x] Teach lint the Outcome rule, with tests. Blocked by: nothing. Done when the requirements hold, the tests pass, `.bc-agent/log.md` and CHANGELOG `[Unreleased]` have a line, and `python3 scripts/lint.py` shows 0 ERROR.

## Outcome

`lint_links` in [scripts/lint.py](../../../scripts/lint.py) now checks a `work/1-planned/` or `work/2-active/` item's `## Outcome` links from the item's folder or from `work/3-done/<current month>/`; other sections keep today's check. Tests: [test_lint_outcome_links.py](../../../scripts/tests/test_lint_outcome_links.py). The scaffold lint does not share this code, and no doc told agents to expect these errors.
