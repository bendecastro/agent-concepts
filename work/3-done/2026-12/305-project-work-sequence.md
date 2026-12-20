# Describe a project Sequence in Markdown and expose it in the work index

Why: A priority list cannot express “prepare this batch, deliver it in two sessions, then investigate and act on the findings”. A dashboard-only plan would exclude text editors and other clients.
Done when: An optional work/sequence.md describes the same ordered work to people, agents and clients of the public work index. Projects without one keep their existing workflow.
Stage: next
Blocked by: 309-cross-project-dependencies
Kind: concept
Source: Owner Sequence interview and confirmed draft scope, 2026-12-20.
Planned: bc-draft-to-ready 2026-12-20
Plan review: Claude Opus 5.5 approved original; Astra reviewer approved dependency amendment
Dependencies: none new; consume the live work-index contract from 309-cross-project-dependencies.
Rounds: 2 blocking reviews, 0 replans
Planned by: pi · openai-codex/gpt-6.3-astra:low
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Weight: Shared, inspectable work order → optional Markdown and an additive index projection, no standalone service.
Settled:
- 2026-12-20: Keep the Sequence separate from item stages and work/order.md. Support individually written steps, named batches, explicit breaks and later steps referring to the results of a particular investigation.
- 2026-12-20: Fix batch membership when saved unless the author explicitly chooses a live selection. Freeze that selection when execution starts and keep it across sessions.
- 2026-12-20: Expose enough structure to distinguish current, completed and upcoming work, decisions and handoffs without requiring a particular dashboard.
Who else runs this: A documentation project can schedule a review after a writing batch. A library maintainer can inspect the same planned release steps in a terminal client.

## Requirements

### Problem Statement

Priority changes as items move. Authors need a stable answer to “which items, which investigation and which session?” even after the backlog changes.

### Solution

One optional Markdown document inside the indexed work directory contains ordered instructions and a distinct continuation record. A read-only work-index projection lets any editor show the same plan, including what was saved but not yet seen. Nothing runs on save.

### User Stories

1. As an author, I want to write, reorder and remove individual future instructions so that editing a run never reprioritizes work.
2. As a planner, I want a named list fixed on save so that later deliveries still target those items.
3. As a maintainer, I want to opt into a live query and see shortages so that I can defer selection without silent substitutions.
4. As a reviewer, I want distinct results, choices and blockers beside their source so that similar investigations cannot share approval.
5. As a client author, I want progress, breaks and a saved-versus-seen signal so that I need neither agent logs nor a second cursor.
6. As a concurrent editor, I want stale writes refused and malformed data identified so that I can repair it without losing work.
7. As an existing user, I want ordinary work data and checks to keep working without enabling Sequences.

### Implementation Decisions

Use the public dependency projection from 309-cross-project-dependencies alongside Sequence data. Batch membership stays local: a foreign blocker changes eligibility only, never rank, membership, plan revision or frozen identity. In step 3 test a mixed batch with no local waits while an external prerequisite changes from open to done and back without a local edit; expose the new reason alongside unchanged selection in both JSON modes.

Document the following v1 interchange in the work-data reference. UTF-8 Markdown, one `sequence` fenced JSON object (exact triple-backtick lines), surrounding prose preserved but not executable. An optional second `progress` fence belongs to continuation, absent means initial state. No YAML dependency, implicit parsing of bullets or shadow database. Example, before execution:

```sequence
{"version":1,"batches":{"docs":{"items":["012-intro","018-index"]},"later":{"live":{"folder":"ready","take":2,"exclude":["021-map"]}}},
 "steps":[
  {"id":"read","kind":"task","text":"Read handoffs"},
  {"id":"prep","kind":"plan","batch":"docs"},
  {"id":"first","kind":"deliver","batch":"docs","items":["012-intro"]},
  {"id":"pause","kind":"break"},
  {"id":"second","kind":"deliver","batch":"docs","items":["018-index"]},
  {"id":"links","kind":"investigate","text":"Check links"},
  {"id":"fix","kind":"act","from":"links","text":"Plan accepted repairs"},
  {"id":"finish","kind":"deliver","batch":"later"}]}
```

- IDs and batch keys are stable unique lower-case dash names within their namespace, never titles, offsets or reusable history slots. Require `id,kind`; `text` nonblank for task/investigate/act, optional elsewhere. `from` must resolve to an earlier investigation. Only investigate accepts `acceptAll` (boolean, absent false). No command interpolation. Reject duplicate keys, unknown fields/kinds/versions, broken fences or invalid types rather than dropping data.
- Plan/deliver require a named batch. Exactly one of ordered nonempty distinct full index `name` values in `items`, or explicit `live` with folder draft/ready, positive integer `take` and optional excluded names. Preview first N in ascending public rank after exclusions; no valid ranks, ambiguous identities or short count means unavailable, not a smaller assignment. This is selection, not eligibility. Fixed saves materialize names, never ranks. Freeze live once at first consuming assignment, not on preview; retain original query and frozen names. A delivery without `items` takes the whole batch; explicit nonempty subsets partition it across deliveries (no overlap or omissions when deliveries exist; validate against preview then frozen list). Breaks are independent steps. No implicit remainder. Missing/renamed members never match by number alone.
- Progress object: `seen` (last acknowledged plan revision), `completed` (ordered prefix of `{id,assignment,outcome}`), `current` (null or `{id,assignment}`), `frozen` (batch key → ordered names), `results` (investigation ID → `{findings,decision,accepted,evidence}`; findings list of `{id,text}`, decision `pending|reviewed|preapproved`, accepted finding IDs from that list, evidence text), `stop` (null or `{kind,at,reason,next}`; kind `break|blocked|decision|finished`, step ID, explanatory text, expected next ID or null), `suggestions` (batch key → `{groups,reason}` with ordered arrays of item names and rationale). Initial collections empty, nullable fields null. An assignment stores exact step object plus referenced batch definition and resolved full membership where applicable, plus bound reviewed result for act. Outcome is evidence text. Match against snapshots, not the current backlog rank. Example after the first instruction (revision abbreviated here only):

```progress
{"seen":"…","completed":[{"id":"read","assignment":{"step":{"id":"read","kind":"task","text":"Read handoffs"}},"outcome":"Read project log"}],"current":null,"frozen":{},"results":{},"stop":null,"suggestions":{}}
```

- Add top-level `sequence` to both JSON modes without changing `format_version` or the shelf/history rules. Missing key means older reader, null means absent. Present object: `revision` (SHA-256 hex of whole file bytes), `planRevision` (same over exact sequence fence content bytes excluding delimiters), `plan`, `progress`, `pending` (`seen` differs, including never seen), `status`, `steps` (ordered `{id,status}` completed/current/upcoming), `batches` (key → `{mode,items}` fixed/live/frozen; unavailable preview null), `diagnostics` (array of `{id,message}`, id nullable). Use null for unavailable scalar/objects and empty lists for unavailable lists. Status precedence unreadable/unsupported/malformed `invalid`, inconsistent protected history or references `conflict`, then stop kind, current `running`, otherwise `ready`. Never infer completion from position alone. Diagnose future shortages locally; do not invalidate unrelated earlier work. A finished stop with new suffix is pending reconciliation, not permission to run. No partial executable plan on invalid input. Keep normal items available, JSON exit success, no Git under no-history; do not turn optional metadata into a queue gate.
- Safe edit protocol for cooperating writers: lock the same sibling `sequence.md.lock` by exclusive creation, reread and compare whole revision (create only against absence), validate candidate and protected snapshots, preserve other fence and prose byte-for-byte, flush a same-directory temporary file, recheck source just before atomic replacement, verify readback, release only own lock and clean temporary files. Refuse symlinks, nonregular targets, stale/busy/unknown state or changed protected assignment/history; report conflict and reload, never auto-break a lock. A plain editor need not cooperate: document the final check/rename race, coordinate exclusive access for such edits and reconcile via version history; no distributed lock promise. Index never writes or takes a writer lock. Publish this as an interoperability contract, not a new general editing service.

### State model

| Source state | Read / older client | Author saves first, then continuation | Continuation saves first / concurrent or offline author |
| --- | --- | --- | --- |
| Absent / old index | null / omitted; no scaffold creation | create on absence; reread before use | no continuation creation; competing create reloads |
| Valid unstarted, fixed or live | preview only; old clients ignore | latest valid suffix wins before pin | stale edit refused; frozen names survive rerank |
| Current or completed prefix | show snapshots and pending change | future only; protected change conflicts | reload and reapply future edits only; no lost progress |
| Break, decision, blocked or finished | show stop and expected next, not automatic resume | new suffix pending; retain stop | compare revision even if plan unchanged; preserve result and evidence |
| Missing item, short query or dangling reference | scoped shortage or structural invalid; no replacement | repair future references then refresh | revalidate against current items; never backfill frozen names |
| Partial write, unknown version, unreadable, stale lock or merged histories | diagnose invalid/conflict; lock alone permits read | repair explicitly, no downgrade | refuse unsafe overwrite; reconcile divergent histories before retry |

### Testing Decisions

Use the public CLI and temporary projects like the existing JSON tests. Table-test every state row and both write orderings as protocol examples; generate permutations of names, moves and breaks with existing Hypothesis to prove fixed/frozen identity, prefix preservation and rank independence. Compare with/without history and unchanged queue output. No agent rule in this item: accuracy-check examples against real CLI output; continuation pressure belongs to 306.

### Out of Scope

No editor, automatic execution, new queue, permission, project migration, change to order or generated README, or dashboard implementation.

### Further Notes

The file contains data, not proof of authorization. `seen` acknowledges the plan, not completion or owner consent.

## Steps

- [x] 1. Review the state model. Blocked by: nothing. Stories: 1–7. A fresh independent reviewer checks missing states, reader versions, identity and writer orderings, including raw text edits. Done when the reviewer approves the table. Out of scope: implementation.
  Review: approved by bc-drain-reviewer 2026-12-20
  Gate: pass no code gate needed at 3e08c1e7 2026-12-20
- [x] 2. Read an optional authored run. Blocked by: Review the state model. Stories: 1, 6, 7. Extend the canonical standalone index and work-data reference together; cover absent, task/break, malformed and future-version documents through both CLI modes on legacy, split and shelf fixtures. Done when a pasted example projects stable IDs, revisions and diagnostics without changing ranking, history, checks or creating files. Out of scope: batch resolution and execution.
  Gate: pass 136 targeted checks at d1b862fa 2026-12-20
  Review: approved by integration 2026-12-20
  Review: changes requested by spec 2026-12-20
  Review: changes requested by standards 2026-12-20
  Gate: pass 142 targeted checks at d1b862fa 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 3. Resolve named work and findings. Blocked by: Review the state model; Read an optional authored run. Stories: 2–4. Exercise the full example, repeated investigations, bad links, exclusions, missing ranks, partial partitions, moves and frozen reranks. Done when changes to priority affect only live previews and every act names one valid producer. Out of scope: approving findings.
  Gate: pass 155 targeted checks at 1c6eb766 2026-12-20
  Review: approved by integration 2026-12-20
  Review: changes requested by spec 2026-12-20
  Review: approved by standards 2026-12-20
  Gate: fail generated grammar deadline at 1c6eb766 2026-12-20
  Gate: pass default grammar and Sequence tests at 1c6eb766 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 4. Distinguish saved from acknowledged. Blocked by: Review the state model; Resolve named work and findings. Stories: 4–7. Project and validate progress, protected snapshots and handoffs; publish edit protocol and before/after fixtures with stale revision examples. Refresh the project scaffold copy via its normal mechanism, check relationship consumers and log/catalogue the change. Done when every state row has CLI evidence or a documented writer trace, examples round-trip, targeted JSON/layout and scaffold-copy tests and lint pass. Out of scope: performing continuation writes.
  Gate: pass 181 targeted checks at 15efd322 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
  Gate: fail membership generator filtering at 1e8eef29 2026-12-20
  Gate: pass 12 targeted checks including failing seed at 1e8eef29 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
  Gate: pass scripts/gate at 41dd0f08 2026-12-20

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent state review (unknown) | 1 | before code | all writer and reader cases | inspect existing fixture coverage |
| Local full gate (about 7 min) | 1 | integration owner only | integrated batch after targeted checks | prepare handoff evidence |

## Notes

Evidence: owner draft and `.bc-agent/log.md` entry “Project Sequence and continuation”; downstream editor, batch and progress drafts 214–216 in bc-agent-dashboard. Contract home: `concepts/bc-setup-project/body/work-data.md`; canonical `work_index.py` beside it, `concepts/bc-setup-project/tests/test_work_index_json.py`, `scripts/tests/test_lint_scaffold_copies.py`. This changes the index used by this project's own gate; keep the standalone copy in sync. Check `concepts/bc-setup-project/RELATIONSHIPS.md` against the additive key; 306 consumes it. No living PRD present.

## Outcome

The optional Sequence reader, fixed and live batches, protected progress, and edit protocol passed Spec and Standards review. The v1 reference is in `concepts/bc-setup-project/body/work-data.md`; eight client vectors are in `concepts/bc-setup-project/tests/sequence-v1.json`. After correcting the name generator without relaxing checks, the full gate passed: 1370 passed, 5 skipped. Continuation writes belong to 306-continue-work-sequence.

Spent: 2h 3m active, 26.3M tokens, $20.13 (estimated; pi 22 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
