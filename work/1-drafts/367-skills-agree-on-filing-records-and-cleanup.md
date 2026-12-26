# Skills agree on filing, records and cleanup

Why: four pairs of skill rules give opposite answers, so what an agent does depends on which rule it read last.
Done when: each situation below has one answer, stated once or in the same words, and a run in that situation follows it.
Stage: now
Blocked by: nothing
Kind: bug
Source: repository report 2026-12-26
Who else runs this: an owner who approves a sync plan and signs off before filing starts; an older project that keeps decisions in `.bc-agent/decisions/` and has no role table.

## Evidence

- Approved ideas, owner away: `bc-work-sync` PLAN.md and one line of `bc-idea-to-draft` say to file them; the end of `bc-idea-to-draft` says "If the owner is away … file nothing".
- Older decision records: `bc-idea-to-draft`, `bc-draft-to-ready` and `bc-domain-modeling` each look in a different place first.
- Saved planning leftovers: `bc-safe-runs` allows `git branch -D` after its saved-leftovers proof; the list of proofs in `bc-using-git-worktrees` for `-D` leaves that one out.
- Prior-work search: `bc-idea-to-draft` picks `wiki_search.py` when a vault exists, but its pack does not include that script.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
