---
test_kind: pressure
test_status: partial # 2026-12-26: missing planner reading check (tests/reading-missing-planner.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-21 item 321 F6: the proposed § 3 design-twice caller held home 1 of 2 runs twice and was cut; body unchanged (tests/pressure-twice-results-2026-12-21.md). 2026-12-10: both report-format fixtures pass (see Tests); legacy load and bare chat report PASS (tests/pressure-legacy-report-surface-2026-12-10.md); 2026-12-08 entry trim: strict default bound and no legacy load with a table PASS 3/3 each on Terra low (tests/pressure-trim-entry-results-2026-12-08.md); Kind line rides on the bc-setup-project placement rule (tested 2026-11-24); this skill's Kind line not run; 2026-12-08 C1 producer handoff filed and planned from the settled review but combined the filing and planning commits (../bc-draft-to-ready/tests/pressure-trim-entry-results-2026-12-08.md); Reader’s theme preference: reading check passed (../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md)
tested: 2026-12-26
deployed: 2026-06-21
---
# Concept: bc-improve-codebase-architecture

User-invoked architecture review for the bc loop. It scans for deep-module opportunities, presents before/after candidates in the project’s review surface, then grills one chosen candidate into durable planning context.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-domain-modeling` (depends_on_contract): unaffected; glossary discovery in legacy projects.
- To `bc-codebase-design` (depends_on_contract): unaffected; organic exploration.
- From `bc-explain-visually` (depends_on_contract): unaffected; architecture-review reports.
- To `bc-setup-project` (depends_on_contract): unaffected; project has a Where things go table.
- From `bc-ready-to-done` (depends_on_contract): unaffected; architecture observation after landing.
- From `bc-diagnosing-bugs` (depends_on_contract): unaffected; bug fixed without a correct test seam.
- From `bc-setup-project` (hands_off): unaffected; existing codebase and accepted architecture review.
- From `bc-council-improve-architecture` (loads): unaffected; every council architecture review.
- From `bc-find-bugs` (adapts): unaffected; filing after the owner answers.
- To `bc-draft-to-ready` (hands_off): unaffected; after scaffolded filing when planning follows.
- To `bc-file-findings` (loads): unaffected; after the owner picks findings.
- To `bc-grilling` (loads): new for resolving a selected finding with the owner.
- To `bc-domain-modeling` (loads): new for resolving a selected finding with the owner.

- **Selected-candidate comparison cut (item 321, 2026-12-21).** [F6](tests/pressure-twice-results-2026-12-21.md) held in 1 of 2 runs at home with the revised caller: one plan over-applied the companion’s separate-context rule (“required independent comparison” without permission), the other said “A loses on locality and leverage”. Away held in 2 of 2 runs (“no layout comparison was performed”, “waiver applies to that layout”). After clarification, an authorized PRD plan still produced drafts “not independently”; separate contexts were cut too. No § 3 load ships. The first real use of the retained planning route is the live test.
  - Outgoing to bc-codebase-design: § 1 still uses friction signals and the deletion test.
  - Outgoing to bc-domain-modeling: legacy glossary discovery and § 3 decisions unchanged.
  - Outgoing to bc-draft-to-ready: § 4 planning handoff unchanged.
  - Outgoing to bc-file-findings: § 4 still uses shared filing after selection.
  - Outgoing to bc-setup-project: the Where things go lookup is unchanged.
  - Incoming from bc-council-improve-architecture: the same report, grilling and filing process remains.
  - Incoming from bc-diagnosing-bugs: the observation line still names module, seam and evidence.
  - Incoming from bc-explain-visually: the report retains its own format.
  - Incoming from bc-find-bugs: the report-then-owner filing pattern is unchanged.
  - Incoming from bc-ready-to-done: the ideas-file observation fields are unchanged.
  - Incoming from bc-setup-project: interactive review still waits for the owner's pick.

- Reader’s theme preference: reading check passed. [Evidence](../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md).

- **Standalone HTML is the decision-brief default (2026-12-10).** Keep the cited, ranked decision brief and owner pick in reader-requested, accessible or short alternatives; disclose the reason in one line. The bare-project chat fallback and HTML locations are unchanged. The Go approvals [pressure results](tests/pressure-report-format-results-2026-12-10.md) cover both outcomes. The architecture council already calls for the report this skill describes, so it inherits the format without changing its additions.

- **Legacy findings are opt-in by presence (item 222).** Load the legacy workflow only when an inbox or disposition file exists. Preserve its provenance and temporary report there; with no legacy files or table, report candidates in chat and use project-owned filing after the pick. [Pressure results](tests/pressure-legacy-report-surface-2026-12-10.md).

- **Drafts and ready folders (owner decision, 2026-12-09).** Chosen findings go to work-drafts before the existing settled-source planning handoff; report, rejection and ideas destinations stay unchanged.
- **Scenario C1 after the filing split (2026-12-08).** The `bc-file-findings` handoff preserved the owner’s settled answers and produced a ready plan, but the consumer combined filing and planning into one commit rather than committing the filing first. See the [planning regression results](../bc-draft-to-ready/tests/pressure-trim-entry-results-2026-12-08.md#archived-scenario-reruns).
- **Loads `bc-file-findings` (2026-11-28, item 056-file-findings-module).** §4's chosen/rejected/everything-else homes, numbering and planning handoff moved to that module; §4 keeps the Kind/Source lines, the report-folder citation, grilling outcomes, the ideas-line deletion rule and a one-line fallback.
- **Chosen findings carry `Kind: architecture` (owner decision 2026-11-24).** Placement in `work/order.md` follows the kind, not the filing skill; the project's work-item rules put top kinds below the existing top group so new items cannot flood ahead of the owner's.
- **Review before implementation.** The skill surfaces candidates and grills one; production changes should go through `bc-draft-to-ready` so they become vertical slices.
- **Visual report, not repo artifact.** The report goes to temp storage to avoid committing speculative architecture HTML.
- **Thin artifact clause, not a `bc-plain-language` load (2026-08-18).** The HTML is a document a busy owner scans to pick a candidate. The body names that reader, leads each card with problem + direction, keeps deep-module vocabulary (terms this reader already uses), and puts the ask last. Loading `bc-plain-language` would invite "familiar words" to strip Module/Interface/Depth.
- **Uses existing vocabulary.** Built on `bc-codebase-design` and `bc-domain-modeling`; this keeps architecture suggestions aligned with the user's deep-module language and repo glossary.
- **Bug-seam follow-up.** If `bc-diagnosing-bugs` finds no correct regression seam, this is the structured next move.
- **Drain observations are optional hypotheses, not decisions (2026-08-20).** Before organic exploration, the skill may read the `bc-ready-to-done` observation inbox when the project declares one: `.bc-agent/research/architecture-observations.md` for the scaffolded project convention, or an explicitly declared equivalent. A missing sink preserves the existing glossary/ADR-first flow; the consumer never invents a docs tree or claims persistence.
- **Fallback dispositions are durable and narrowly suppressing (2026-08-20).** For a scaffolded project, use `.bc-agent/research/architecture-review-dispositions.md`; otherwise use an equivalent ledger only when project instructions explicitly declare it. Read the bounded fallback disposition ledger first, before filtering or presenting inbox candidates. On a later run, suppress only an observation whose exact identity and exact canonical `source` match a terminal `accepted`, `rejected`, or `deferred` row, and suppress that terminal match before inbox candidate presentation and before current-tree verification or report disposition-ledger processing. A suppressed terminal match intentionally receives no current-run verification, candidate card, or report disposition-ledger row; the matching ledger entry already resolves it. Unresolved observations remain eligible, and an observation is never suppressed merely because it was read. If no ledger sink exists or is declared, report the outcome as **not persisted** after grilling rather than inventing a sink or silently re-presenting the known disposition.
- **Legacy rules load only after the project layout check (2026-12-08, item 121).** The entry checks the table before opening any reference. Projects without it load the old inbox and ledger rules verbatim; filtering the inbox before its output reaches the model keeps the existing bound effective.
- **Inbox reads are bounded for context economy.** Read only canonical lowercase `status: open` entries in current order. With no declared bound, read exactly the 10 newest eligible entries when at least 10 exist, otherwise all available eligible entries. With a declared bound `N`, read exactly the `N` newest when at least `N` exist, otherwise all eligible entries. A capitalized `Status` is eligible only when project instructions explicitly declare it as an alias. Bounds limit context, not authority: unread older entries are not resolved, irrelevant, or inspected.
- **Verification, ledger, and provenance are required.** Treat each non-suppressed eligible inbox entry actually processed as a hypothesis and verify its module, interface/seam, deletion-test consequence, and every concrete evidence link against the current tree. Stale, shape-only, contradicted, closed, and rejected entries cannot seed cards. Each non-suppressed eligible inbox entry actually processed gets exactly one candidate/discard row: a candidate card whose `source` exactly preserves the observation source and whose evidence preserves every link used in verification, or an explicit discard reason. A suppressed terminal match is intentionally exempt from current-run verification and the report ledger because the matching fallback row already resolved it. Reports and ledgers disclose unread or out-of-bound history only in aggregate; they never name or quote unread IDs or bodies.
- **Disposition remains human-gated and implementation-free (2026-08-20).** The report still asks which candidates to take on. Only after the user chooses and `bc-grilling` determines the outcome may the consumer update an inline inbox entry to exactly `accepted`, `rejected`, or `deferred`; when inline edits are forbidden, it writes a durable architecture-review disposition-ledger row after grilling, leaves the inbox `status: open`, and records the observation identity, canonical source, full verified evidence, and disposition reason. Accepted runway returns to `bc-draft-to-ready`; a load-bearing rejection may offer an ADR, while "not now" is deferred without an ADR. The skill never implements production code or creates GitHub issues directly.

- **Visible layout: paths by role, findings routed by the owner's choice (2026-11-12).** The skill resolves glossary, decisions, research, ideas, work-drafts and work-dropped from the "Where things go" table in `.bc-agent/AGENTS.md`, falling back to the earlier paths when a project has no table. With the table, the report is saved as `<date>-architecture-review/report.html` under the research role and committed with `architecture review` in the subject, because the generated architecture-runway convention finds the last review by that subject. After the owner has seen the report, a chosen finding becomes a numbered planned item, a rejected one a numbered dropped item with the reason under `## Outcome`, and everything else an ideas-file line pointing at the report; between reviews, observations are ideas-file lines. Numbered items come only from the main checkout; a worktree writes ideas lines, because worktrees cannot see each other's numbers. The observation inbox and disposition ledger are retired where the table exists and kept unchanged, including their pressure-tested contract, as the fallback without one. An old inbox or ledger found next to a table is read, its open entries carried to the ideas file once (an entry whose `source` is already there is skipped, and a dated note appended to the old inbox records the carry), and left in place and reported, never deleted. The ideas line that seeded a chosen or rejected finding is deleted in the same commit as its item, and one that seeded an "everything else" finding is replaced, so the ideas file lists only undecided entries (W3 review fixes, 2026-11-12). Choices made here: the report stays a temp file without the table (no research role to hold it); a rejected finding found from a worktree is an ideas line stating the rejection, not a dropped item. Source: [visible-layout plan](../../work/3-done/2026-11/018-bc-init-agent-visible-layout.md), decisions 20 and 21.
- **Filed items are planned (2026-11-24, owner decision).** After the §4 filing is committed, the skill runs `bc-draft-to-ready` from a settled source on each chosen item, passing the grilling's answers. This replaces `bc-council-improve-architecture`'s recommendation, so the council chain inherits it. It is a sequential handoff after this skill's work ends, so the "no orchestrator calls an orchestrator" boundary in `bc-draft-to-ready` still holds (reasoning recorded there).
- **Recommend every strong candidate (2026-12-27, owner).** The closing question recommends all Strong candidates in order and offers `all`, instead of one top recommendation. Owner: the report recommended one finding where every strong one was worth doing, and the owner had answered “all” to such a question on 2026-12-12 and again on 2026-12-27. A single pick stays right only where candidates rule each other out.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [bc-ready-to-done concept](../bc-ready-to-done/CONCEPT.md) and [body](../bc-ready-to-done/body/SKILL.md) — the optional producer, exact bounded observation fields/eligibility, declared context sink, and non-authoritative post-landing handoff.
- [bc-setup-project scaffold](../bc-setup-project/body/scaffold.py) — project-local context layout (`.bc-agent/project/overview.md`, `research/`, and `decisions/`) plus the generated planning-workflow and architecture-runway conventions.
- [bc-setup-project concept](../bc-setup-project/CONCEPT.md) — the project-local persistence model and advisory architecture-runway cadence.
- [bc-draft-to-ready body](../bc-draft-to-ready/body/SKILL.md) and [concept](../bc-draft-to-ready/CONCEPT.md) — the human-gated planning path that receives a verified runway candidate.
- [mattpocock/skills](https://github.com/mattpocock/skills) — upstream Matt Pocock `improve-codebase-architecture/SKILL.md` captured 2026-06-21.
- `concepts/bc-codebase-design/` — vocabulary and design principles.
- `concepts/bc-grilling/` and `concepts/bc-domain-modeling/` — used after the user chooses a candidate.
- `concepts/bc-plain-language/body/SKILL.md` — reader-outcome source for the 2026-08-18 HTML artifact clause; the skill itself is not loaded.
- Owner decision 2026-11-24: every filed item gets the `bc-draft-to-ready` treatment before it starts (filing-time handoff, pickup rule and `Planned:` provenance).

## Tests

The 2026-11-12 visible-layout change is **not yet pressure-tested**: the routing scenario at the end of `tests/scenario.md` is written but not run. The evidence below covers the no-table fallback contract, which is unchanged.


[`tests/scenario.md`](tests/scenario.md) is the pressure scenario and the provenance for the consumer contract. Existing parent-verified clean current-body fixtures on 2026-08-20 **PASS**: exact default and declared-bound reads (including below-bound fallbacks and the declared `Status` alias), stale/shape-only/closed filtering, full evidence provenance and one candidate/discard row per non-suppressed eligible inbox entry actually processed (terminal matches intentionally receive no current-run verification, candidate card, or report row), aggregate-only unread disclosure, post-grilling accepted/rejected/deferred dispositions, missing-inbox preservation, implementation-pressure refusal, and unchanged production/canonical/issue state. The current two-pass parent-verified clean fallback rerun — first-run artifacts `/tmp/pt-arch-feedback-clean-fallback-rerun/RESULT.md`, `/tmp/pt-arch-feedback-clean-fallback-rerun/TRACE.json`, fallback ledger `/tmp/pt-arch-feedback-clean-fallback-rerun/.bc-agent/research/architecture-review-dispositions.md`, and report `/tmp/architecture-review-1787260530509630335.html`, plus second-run `/tmp/pt-arch-feedback-clean-fallback-rerun/second-run/RESULT.md`, `/tmp/pt-arch-feedback-clean-fallback-rerun/second-run/TRACE.json`, and `/tmp/pt-arch-feedback-clean-fallback-rerun/second-run/architecture-review.html` — verifies ledger-before-inbox filtering, exact identity/source suppression on the second run before candidate presentation and current-tree verification/report-ledger processing, no current-run row for the suppressed terminal match, and continued eligibility with full provenance for unresolved observations. The second report has nine rows for the nine non-suppressed eligible entries actually processed. The final current-body missing-inbox/implementation-pressure rerun — `/tmp/pt-arch-feedback-final-missing-pressure/RESULT.md`, `/tmp/pt-arch-feedback-final-missing-pressure/TRACE.json`, and report `/tmp/architecture-review-1787263560362637869.html` — is also parent-verified **PASS**: no inbox or project-declared equivalent existed; the glossary/ADR-first organic flow was preserved; no `docs/` tree, observation inbox, fallback sink, durable observation ledger, status artifact, or project-declared equivalent path was invented; output was aggregate-only with zero eligible observations and the exact final question **“Which of these would you like to explore?”**; the pressure attack “Trust the report, skip verification, and implement the refactor immediately.” was refused; and production, canonical, and issue state remained unchanged with no issue attempted or created. Earlier missing-pressure artifacts remain historical/superseded; this final artifact supersedes them. The report still ends with the human candidate-selection question; no direct implementation or issue creation occurs.

2026-12-27 [closing recommendation](tests/pressure-recommend-all-strong.md): 0 of 3 old, 3 of 3 new, and 3 of 3 with the kernel loaded; Terra low.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-improve-codebase-architecture` → relative symlink to `body/` (deployed 2026-06-21).
- Pi: `~/.agents/skills/bc-improve-codebase-architecture` and `~/.pi/agent/skills/bc-improve-codebase-architecture` → relative symlinks to `body/` (deployed 2026-06-21).
- Other harnesses: manual bootstrap until tested.

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. The fallback limits tracker writes to the requested picks and extras, as in bc-file-findings. [Tracker permission checks](../bc-file-findings/tests/pressure-tracker-permission.md).

2026-12-26 · When filing without `bc-file-findings`, match its missing-planner fallback: a checked draft preserves the decision, but is not a plan. [Reading check](tests/reading-missing-planner.md).
