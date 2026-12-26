# Lint finishes in under five seconds with the same findings

Why: agents start lint hundreds of times a day here, and each run takes about ten seconds on a quiet machine.
Done when: `python3 scripts/lint.py` finishes in under 5 s on the machine measured below, and reports the same findings as before on the same tree.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a contributor with a long private-terms list; one with no list at all, whose lint already skips the slowest part.

## Steps

- [ ] needs planning

## Notes

Observed 2026-12-26 at `db7426f4`. Report: `2026-12-26-repo-report-and-release-0.22.0-session.md` in the reflection report folder, proposal 1.

- **How slow.** 9.8 s for one run at 18:12 GMT, load average 3.7. Under a profiler, 6.4 of 11.9 s was in `lint_personal_terms` in `scripts/lint.py`, which searches every tracked file for the terms in the private list. Next: `lint_standalone_skills` 1.4 s, `lint_links` 0.8 s, `lint_repeated_text`, `lint_host_paths` and `lint_conflict_markers` about 0.6 s each.
- **How often.** In one session and its child agents, 212 commands started lint 289 times. Those commands took 53 minutes in total; some also did other work, and child agents ran side by side. Five hit their time limit.
- **Where else.** All 13 sessions in this repository in the 7 days before ran it. Not known: how it runs on the other machines.
- **What the change would do.** Shorten every one of those runs. It would not reduce how often agents run lint.
- **What covers part of it today.** The commit hook scans staged files only and takes 0.14 s.
- **Idea, not tried.** Remember results per unchanged file, or search with a cheap filter first. A stale memory could hide a private term, so the plan must say how a changed list or file is noticed.
- **Cost (estimate).** One small step in one script, plus a comparison of findings before and after. No model runs.
- **Overlaps.** No open draft.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
