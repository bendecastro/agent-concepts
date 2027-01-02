# Skills agree on filing, records and cleanup

Why: four pairs of skill rules give opposite answers, so what an agent does depends on which rule it read last.
Done when: each case has one rule, its callers agree, and the paired runs in [Requirements](requirements.md) show both the action and its limit.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: bug
Source: repository report 2026-12-26
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: avoid missed approvals, split records, skipped searches and unsafe cleanup → correct the competing sentences, not a new helper, pack or lint rule
Plan review: independent reviewer 2026-12-26: filing edit dropped at bc-work-sync, cleanup steps written out, decisions rule stated in the same words, no state table needed, see Changes after review
Who else runs this: a service team whose owner signs off after approving a sync gets only the agreed drafts; an older library with no role table or search helper keeps its decision history and still checks prior work.

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–4. A fresh reviewer, not the planner, challenges [the table](requirements.md#state-model), especially stale approval and branch replacement between removals.
  Done when: the reviewer approves the outcomes for missing, mixed and interrupted evidence and either order of the writers.
  Out of scope: implementation, a model runner or treating plan review as this check.

- [x] **File confirmed promotions.** Blocked by: Review the state model. Story 1. Apply F in `concepts/bc-idea-to-draft/body/SKILL.md` and `concepts/bc-work-sync/body/PLAN.md`.
  Done when: F−/F+ leave proposals unfiled and promote only approved lines, each removed in its draft's commit.
  Out of scope: changing tracker permissions, the missing-intake fallback, numbering, or planning drafts.

- [x] **Use one decisions folder.** Blocked by: Review the state model. Story 2. Apply D in `concepts/bc-domain-modeling/body/SKILL.md`, `concepts/bc-idea-to-draft/body/SKILL.md`, `concepts/bc-draft-to-ready/body/SKILL.md` and `concepts/relationships.json`.
  Done when: D−/D+ show both readers and the writer using one history; regenerated views pass lint.
  Out of scope: moving existing records, glossary and plan locations, or lowering the ADR bar.

- [x] **Search without a bundled helper.** Blocked by: Review the state model. Story 3. Apply S in `concepts/bc-idea-to-draft/body/SKILL.md` and correct the matching “where a vault is present” at `concepts/bc-idea-to-draft/CONCEPT.md:38`.
  Done when: S−/S+ find and verify the planted implementation with and without a working vault helper; neither reads the entire vault.
  Out of scope: adding a wiki dependency, installing tools or changing the vault search implementation.

- [x] **Release only the saved planning snapshot.** Blocked by: Review the state model. Story 4. Apply C in `concepts/bc-safe-runs/body/SKILL.md` and `concepts/bc-using-git-worktrees/body/SKILL.md`.
  Done when: C−/C+ keep unproved work and release only the saved pair, with a recoverable patch recorded before removal.
  Out of scope: builder or claim cleanup, new proof types, force-removing worktrees, real cleanup or changing retention.

## Notes

Serialize F, D and S (shared intake files); C can run alongside them (disjoint concepts). Coordinate planner edits with `354-filing-skills-ask-before-posting-to-a-tracker` and intake/sync metadata with `359-small-skill-defects-from-the-standalone-audit`. Test copies, not the running planner or driver's installed skills.

Each build includes [tests and edge checks](requirements.md#testing-decisions). The integrator combines `index.md` and `.bc-agent/log.md` updates and runs `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py`. No deploy or release.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 2 | Model before edits; combined diff after tests | All four cases | Read existing fixtures; then check evidence links |
| Pressure tests (under 3 min 23 s for five dry runs) | 40 initial | F and C: 2 rows × 2 arms × 3; D and S: 2 × 2 × 2 each | Freeze each pair; repeat only affected candidate pairs on a rewrite | Check other edges and grade completed runs |
| Integrated local gate (about 7 min) | 1 | Integration session only | Share across the batch | Prepare closeout evidence |

## Outcome

The skills now agree on where confirmed ideas are filed, on one decisions folder, on searching without a bundled helper, and on removing only the saved planning snapshot (`f80f176f`, `9cbcc72c`). All pressure runs held on the final wording. Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 4h 35m active, 73M tokens, $60.41 (estimated; pi 19 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
