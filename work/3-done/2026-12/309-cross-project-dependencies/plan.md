# Resolve work dependencies across projects without expanding drain scope

Why: An editor was marked unblocked even though its producer in another project had not shipped the required data. Agents had to compare two queues and read prose to discover the real order.
Done when: A mixed local and qualified Blocked by line drives fresh eligibility, explains upstream and reverse impact to agents and dashboard clients, and never authorizes foreign work. Offline checks and local ordering remain reproducible.
Stage: next
Blocked by: nothing
Kind: concept
Source: Owner cross-project dependency decisions, 2026-12-20; downstream Sequence editor waiting for 305-project-work-sequence.
Planned: bc-draft-to-ready 2026-12-20
Plan review: Astra reviewer and re-reviewer, approved after explicit state-review prerequisites
Dependencies: none new
Who else runs this: A service waiting on a schema project sees the exact missing upstream item. A standalone documentation site with no registry retains its current queue.
Rounds: 4 blocking reviews, 0 replans
Planned by: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · openai-codex/gpt-6.3-astra:medium
Weight: One portable dependency declaration for humans and automation → extend the existing index, not a second scheduler or an always-running service.
Settled:
- 2026-12-20: Shared local registry, upstream done only, unresolved means blocked. Support mixed edges, transitive and reverse discovery, cycles and dashboard visibility. Resolve before Sequence. Execution is separate.
Open questions: none

## Requirements

See [requirements.md](requirements.md) for stories, state model, interface, client handoff and evidence.

## Steps

- [x] 1. Review the state model. Blocked by: nothing. Stories: 1–5. Done when an independent reader approves identity, closure, partial results, mixed versions and claim timing against the table. Out of scope: implementation.
  Review: approved by bc-drain-reviewer 2026-12-20
  Gate: pass no code gate needed at 1705cc55 2026-12-20
- [x] 2. Resolve a direct external blocker. Blocked by: Review the state model. Stories: 1, 2, 5. Extend the canonical standalone reader, reference and registry example. Done when a two-project CLI fixture moves from waiting to eligible and back without a local edit, wrong and unavailable identities fail closed and local validation, order and checks remain portable. Out of scope: transitive foreign paths and dispatch.
  Gate: fail installed-copy equality at 269e6cbc 2026-12-20
  Gate: pass copy refresh and direct checks at 269e6cbc 2026-12-20
  Review: approved by integration 2026-12-20
  Review: changes requested by spec 2026-12-20
  Review: changes requested by standards 2026-12-20
  Gate: pass 246 targeted checks at 269e6cbc 2026-12-20
  Review: changes requested by spec 2026-12-20
  Review: approved by standards 2026-12-20
  Gate: pass 67 targeted checks at 269e6cbc 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 3. Explain both directions. Blocked by: Review the state model; Resolve a direct external blocker. Stories: 2, 3, 5. Done when live reads expose mixed paths, cycles and partial coverage, an explicit reverse lookup returns distinct affected items, and the published consumer fixtures prove the dashboard handoff below. Out of scope: edits to other repositories or an execution queue.
  Gate: pass 106 targeted checks at 54f76fb8 2026-12-20
  Review: approved by integration 2026-12-20
  Review: changes requested by spec 2026-12-20
  Review: changes requested by standards 2026-12-20
  Gate: pass 111 targeted checks at 54f76fb8 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 4. Use the same result at planning and claim. Blocked by: Review the state model; Explain both directions. Stories: 1, 4, 5. Update setup/migration, planning, work-sync and delivery consumers as applicable. Done when a fresh install and upgrade agree on authoring, preflight, claim, resume and independent work, and each changed rule holds under its paired scenarios. Refresh this checkout through the supported scaffold path; record relationship impact, status, catalogue and log, run targeted tests and lint. Out of scope: upstream dispatch, release and automatic rewriting of existing items.
  Gate: pass 128 targeted checks at 0a855981 2026-12-20
  Review: approved by spec 2026-12-20
  Review: changes requested by standards 2026-12-20
  Gate: pass 3 migration checks at 0a855981 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
  Gate: pass scripts/gate at e9093be8 2026-12-20

## Schedule

| Slow step | Runs | Why | Batch | During wait |
| --- | --- | --- | --- | --- |
| Independent state review | 1 | before code | all table rows | inventory fixtures |
| Paired pressure | two per scenario per changed discipline, duration unknown | blind and instructed | isolated fixtures; reuse compatible scenarios | check transcripts and artifacts |
| Integrated gate (about 7 min) | 1 | integration owner | batch after targeted checks | prepare client evidence |

## Notes

The downstream client handoff in requirements is a separate repository change, not authority to start that repository's drain. Keep the existing editor prerequisite until its checkout and consumers support this contract.

## Outcome

Independent state review (269e6cbc), direct resolution (54f76fb8), bounded graph and reverse lookup (0a855981), workflow checks and migration (e9093be8). Both review axes approved. Full gate: 1292 passed, 5 skipped. Paired pressure evidence and caveats are in the setup concept's pressure-qualified-waits report. Downstream adoption and cross-project execution remain separate.

Spent: 2h 4m active, 24.7M tokens, $20.72 (estimated; pi 25 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
