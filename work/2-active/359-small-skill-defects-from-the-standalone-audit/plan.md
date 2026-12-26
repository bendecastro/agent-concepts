# Small skill defects found by the standalone audit

Why: a reviewer rejected the step tick a builder had to supply. Other instructions lose information at handoff, point to the wrong file or assume an installation the user may not have.
Done when: each finding in [Requirements](requirements.md) is fixed with its named evidence or closed with the reason and missed row, never counted as a pass.
Stage: now
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Held by: pi 01a2b2c7 since 2026-12-26 15:17 UTC
Who else runs this: a terminal application team gets usable capture instructions in a worker packet; a learning vault can promote with an available Pi model.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: correct the instructions where they disagree → short replacements, two reference cleanups and one runner option, not new workflows or dependencies.
State model: none, no change to who writes a tick, record or commit, its format or its lifecycle; review checks an existing diff and model selection reads one invocation's environment.
Plan review: independent reviewer 2026-12-26: approved with fewer model runs and no generated-value test, see Changes after review

## Steps

- [ ] **Expect the builder's step tick and regenerated index** (story 1; blocked by: nothing). Correct the Spec sentence in `bc-ready-to-done` first. Done when: the review replay accepts just the required pair and reports the extra edit with evidence. Out of scope: landing checks, driver ownership, issue-source exceptions or widening reviewer access.
- [x] **Give workers and reviewers usable handoffs** (stories 2–4; blocked by: nothing). Amend `bc-design`, `bc-work-sync` and `bc-tdd` at delegation only. Done when: the two packets stand alone and the builder records both decisions in permitted output; grade the three pairs in Requirements. Out of scope: design criteria, publishing, reviewer roles and test-level changes.
- [x] **Use the project's existing records** (stories 5–6; blocked by: nothing). Correct the rejection example and hosted glossary references. Done when: both record pairs write only to the intended homes or give the required one-line answer. Out of scope: tracker actions, changes to host detection, scaffolding or data migration.
- [x] **Finish filing without inventing a plan** (story 7; blocked by: nothing). Correct the two missing-filer fallbacks and graph together. Done when: both callers leave usable drafts without a planner and still hand off when present; graph lint passes. Out of scope: changing the shared filer, numbering or approval.
- [x] **Correct setup guidance and renamed-skill redirects** (stories 8–10; blocked by: nothing). Keep the two setup edits together; check the five stubs as one repeated rule. Done when: the migration, pack and redirect checks in Requirements hold. Out of scope: running migrations, installing skills, changing packs, removing aliases or restoring retired search.
- [x] **Let the vault operator select the promotion model** (story 11; blocked by: nothing). Change the per-vault runner, its README and fake-Pi tests. Done when: the override test fails against the old argv, passes with the fix, and default, failure and no-op checks hold. Out of scope: real model calls, retry, timer installation, prompt or commit-policy changes.

## Notes

The [audit](../../../docs/research/2026-12-25-skills-without-kernel/final-state.tsv) omits the tick conflict (`.bc-agent/log.md:4016` “The review and build contracts disagree about work-folder ticks”). By the 2026-12-26 planning assignment, the `.git` brief copy belongs to `366-council-keeps-private-text-and-seats-hidden` and the ticket label to `354-filing-skills-ask-before-posting-to-a-tracker`; neither is resolved here.

DECISION: agent choice — group by check, not by file count; the review contract changes the reviewing tool, so verify that fix against the existing builder contract before relying on it, 2026-12-26.

The review fix, handoffs, setup/aliases and runner can start in parallel with each other, the record fixes and `355-self-improve-finds-a-lasting-home-for-installed-skill-fixes` (distinct bodies and test files). Records and filing share `concepts/relationships.json`: serialize those edits. Use separate worktrees for ticks/indexes. Reconcile concurrent drain, setup, sync and intake edits before landing. One integrator combines index, log and generated files. No release.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure (historically under 3 min 23 s for five dry runs) | 9 pairs × 2 rows × 2 arms × 2 runs | Attack and required action; none publishes or deletes | Same harness, isolated cases | Check migration and pack text, fake-Pi tests |
| Independent review (1–3 min per round) | 1 initial round | Both axes for public interface; don't rely on the candidate exception to clear itself | Combined diff | Check evidence against logs |
| Integrated gate (about 7 min) | 1 per tree | Integration only | Full batch | None |

## Outcome
