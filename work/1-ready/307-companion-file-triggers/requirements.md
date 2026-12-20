# Requirements: name the moment for every must-follow companion file

## Problem

An entry file that links a companion with "see X", "consult X" or "as relevant" leaves the reader to decide whether to open it, and readers skip it. Item 304's pressure runs showed `bc-design` agents never opening `principles.md` while it was linked "as relevant"; item 302 records Haiku 5.5 low skipping `bc-code-review`'s `review-loops.md` for the same reason. The authoring guidance says only "loaded only when needed" (root `AGENTS.md` § Implement/Update: "a lean entry file linking to format/reference files loaded only when needed") and "details loaded just-in-time" (`concepts/bc-prompting-agents/body/SKILL.md` line 18), never that the link must say when.

## Solution

1. One authoring sentence in `bc-prompting-agents`, with the root `AGENTS.md` progressive-disclosure clause pointing at it.
2. Rewrite the eight weak links on the owner's fix list so each names the moment to read its file ("Before X, read Y").
3. Evidence: cite 302's replay; a reading check per rewritten link; one fallback pressure test only if that replay shows no difference.

## User stories

1. As an agent following a skill, I open a companion file at the moment its rules apply, because the entry file names that moment.
2. As an agent writing a skill, I find in `bc-prompting-agents` that a must-follow companion is linked with its moment, not "see X".
3. As a contributor reading `AGENTS.md` § Implement/Update, I am pointed at that rule from the progressive-disclosure clause.

## Verified link table (current text, 2026-12-20)

Survey rows were re-checked against the present files. Every concept exists under `concepts/`; none is private. Line numbers are as of commit `5aed405c`.

| # | Concept, line | Current text (quoted) | Proposed moment | Why this moment |
|---|---|---|---|---|
| L1 | `bc-ready-to-done/body/SKILL.md:52` | "auditor and code-review `reviewer` jobs get no skills up front (`[review-contract.md](review-contract.md)` gives the reviewer the `bc-codebase-design` vocabulary and says when to load `bc-codebase-docs`)" | Before writing a reviewer's assignment, read review-contract.md (keep the rest of the parenthetical's facts) | The driver writes the assignment; `review-contract.md` § Scope for every packet says what it must carry ("pass its **Blocking scope** in the assignment"). |
| L2 | `bc-ready-to-done/body/SKILL.md:99` | "escalate permanently on a pre-review gate rejection or any Critical finding; see `[review-contract.md](review-contract.md)`." | When recording a review tier, read `[review-contract.md § Review tiers](review-contract.md#review-tiers)` | Tiers are recorded at selection, before the review phase routes the driver to the contract (line 165). § Review tiers holds a tier-2 trigger the entry file lacks: "any diff touching a public interface, a security/privilege boundary, or installed/launcher topology". |
| L3 | `bc-tdd/body/SKILL.md:54` | "These survive refactors. See `[tests.md](tests.md)`." | Before choosing a test's assertions, read tests.md | `tests.md` § Good tests lists what an assertion should check ("Uses the public API only", "One logical assertion per test"). |
| L4 | `bc-tdd/body/SKILL.md:56` | "See `[mocking.md](mocking.md)` for where mocking is and isn't appropriate." | Before choosing a test double or designing a seam for one, read mocking.md | Line 92 ("When a test needs a fake or a patch, read `[mocking.md](mocking.md#anti-pattern-mock-internals)`") already routes to the anchored section only; the opening "When to mock" list and "Designing for mockability" (lines 1–50) are reachable only through line 56. |
| L5 | `bc-security-audit/body/SKILL.md:76` | "See `[validation and reporting](VALIDATION-AND-REPORTING.md)` for evidence handling." | Before running any check on a candidate or recording its evidence, read `[validation and reporting § Bounded execution and evidence](VALIDATION-AND-REPORTING.md#bounded-execution-and-evidence)` | The line closes § Execution boundary, which applies in guidance mode too; the linked section holds the confinement and evidence rules ("explicit CPU, memory, process, output-size and time bounds"). The survey's "before sharing candidate evidence" names a later moment than the rules govern. Line 96 (full-audit step 3, "Follow [validation and reporting]") is already triggered and stays. |
| L6 | `bc-work-sync/body/SKILL.md:51` | "Look for each of these; `[PLAN.md](PLAN.md)` gives the plan's format." | Before drafting the plan, read PLAN.md for its format | `PLAN.md` holds the plan's sections; the gate (line 17) requires "ONE plan in chat in the format of PLAN.md". |
| L7 | `bc-design/body/SKILL.md:12` | "Consult `[surfaces.md](surfaces.md)` for platform conventions and capture." | Before choosing sizes or units for a host, or what to capture, read surfaces.md | `surfaces.md` holds design-time rules too ("CSS-pixel metrics in web standards are not universal native or terminal units"), not only capture. Do **not** use the survey's "Before planning captures": `scripts/lint.py` `MOMENT_OWNERS` maps "before planning" to `bc-draft-to-ready` and would warn. The `principles.md` row of the survey is already fixed by item 304 (line 12 now reads "Read `[principles.md](principles.md)` before changing failure or partial-failure handling, …"). |
| L8 | `bc-usability-testing/body/SKILL.md:32` | "What a reusable lab holds (frozen build, seeded fixture, upgrade path, tester-only and replayer-only commands, offline media, cleanup, smoke test): `[lab.md](lab.md)`." | Before building or reusing a lab, read lab.md — moved to the top of § 1. Set up a disposable world, replacing the trailing sentence | The link sits at the end of § 1's last paragraph, after the setup it governs. |

Out of scope, on the survey but not on the owner's fix list: `bc-ready-to-done` `roles.md` (line 52), and all `bc-seo`, `bc-teach`, `bc-obsidian-*` and `bc-json-canvas` rows.

## The authoring rule

- **Home:** `concepts/bc-prompting-agents/body/SKILL.md` § First: choose the altitude, the **Context economy** bullet (line 18), which already owns progressive disclosure ("Progressive disclosure (lean entry file, details loaded just-in-time) is this principle applied to skill structure"). `rg` over `concepts/*/body` finds no other owner of this rule.
- **Form:** one added sentence plus its why, appended to that bullet, not a new block: link a companion whose rules the reader must follow with the moment to read it ("Before X, read Y"), not "see Y" or "as relevant"; why: item 304's readers skipped `principles.md` while it was linked "as relevant" and missed every rule in it. Its example names no other public skill (lint flags a public body that says to load another skill without a `loads` edge).
- **Pointer:** root `AGENTS.md` § Implement/Update, the parenthetical "progressive disclosure: a lean entry file linking to format/reference files loaded only when needed", gains "each linked with the moment to read it (see `bc-prompting-agents`, Context economy)".

## Relationship edges (from each `RELATIONSHIPS.md`)

| Concept | Edges | Why unaffected |
|---|---|---|
| bc-prompting-agents | out: loads `bc-minimal-solution-ladder` (before adding a rule); depends on `bc-security-audit` mode gate. in: adapts from `bc-continue-work-sequence`, `bc-explain-visually`, `bc-security-audit`; hands off from `bc-self-improve` | The sentence goes into Context economy, which none of these edges cites (they cite Loading is not authorization, scope, ambiguity, evidence). The ladder load is honoured: the sentence extends an existing bullet. `bc-self-improve` proposals gain the rule as intended; its handoff contract is unchanged. |
| bc-ready-to-done | out: loads `bc-code-review` (review scope; plan check), loads `bc-codebase-docs` (source `review-contract.md#independent-scopes`), plus contracts with `agent-kernel`, `bc-draft-to-ready`, `bc-durable-subagents`, `bc-setup-project`, `bc-tdd` and others. in: `bc-continue-work-sequence`, `bc-dispatching-parallel-agents`, `bc-draft-to-ready`, `bc-setup-project`, `bc-tdd` | L1 keeps the "says when to load `bc-codebase-docs`" fact; L2 changes only when the driver reads an existing section. No tier, axis, packet or claim rule changes; no incoming edge cites § Jobs line 52 or the tier sentence. |
| bc-tdd | out: hands off to `bc-diagnosing-bugs`; contracts with `bc-domain-modeling`, `bc-draft-to-ready`, `bc-ready-to-done`; loads `bc-safe-runs`. in: `agent-kernel`, `bc-code-review` (Test levels, Tests that lie, Test layout, Level 3), `bc-draft-to-ready`, `bc-find-bugs`, `bc-ready-to-done`, `bc-setup-project`, `bc-swarm` | L3/L4 edit § Philosophy routing only; every incoming edge cites Test levels, Tests that lie, Test layout, `formal.md` or `properties.md`, none of which changes. |
| bc-security-audit | out: adapts `bc-code-review`, `bc-prompting-agents`; loads `bc-durable-subagents`. in: `bc-council-audit-security` (loads; execution boundary has one home here), `bc-find-bugs`, `bc-prompting-agents` (mode gate) | L5 keeps the execution boundary's home and rules; it only names when to read the existing section. The council consumer loads this skill and inherits the trigger. The mode gate is untouched. |
| bc-work-sync | out: hands off to `bc-draft-to-ready`, `bc-idea-to-draft` (source `PLAN.md`); loads `bc-durable-subagents`; contract with `bc-setup-project`. in: `bc-ready-to-done`, `bc-setup-project` (`Last reviewed:` line) | L6 changes no plan format or handoff; `PLAN.md` is unchanged. |
| bc-design | out: hands off to `bc-explain-visually`; adapts `bc-minimal-solution-ladder`; contract with `bc-setup-project`. in: `bc-design-powerful-simplicity`, `bc-explain-visually`, `bc-performance-guardrails`, `bc-setup-project` (twice), `bc-usability-testing` | L7 strengthens routing to `surfaces.md`, which stays the capture home that `bc-design-powerful-simplicity` relies on for verification; no cited section (Report, `design-framework.md`) changes. |
| bc-usability-testing | out: loads `bc-design`, `bc-durable-subagents`, `bc-file-findings`, `bc-safe-runs` (source § 1). in: none | L8 moves one sentence within § 1; the `bc-safe-runs` load in § 1 is untouched. |

No edge is added, removed or changed, so `concepts/relationships.json` and the generated views stay as they are.

## Testing decisions

- **Before/after evidence:** the replay in `302-review-loop-stop-on-weaker-models` (blind, unchanged and candidate arms on Haiku 5.5 low; results filed under `concepts/bc-code-review/tests/`). It tests the same failure: a reader who skips a linked companion file. Owner triage, 2026-12-20, dropped a second pressure test of that failure. In `bc-prompting-agents` `CONCEPT.md` § Tests cite it as reader-side evidence for moment-named links; the authoring rule itself has a reading check only (plan check, 2026-12-20).
- **Reading check per concept:** each rewritten link is one fixed action at a named moment, the bar in root `AGENTS.md` § Test ("one fixed action at a named moment, with nothing to weigh"). One file per concept, `concepts/<concept>/tests/reading-check-companion-moment-<build-date>.md`, in the shape of `concepts/bc-prompting-agents/tests/reading-check-weigh-additions-2026-12-18.md` (sentence, moment, linked section exists, why a reading check suffices, result). For `bc-prompting-agents` the check covers the authoring sentence and the `AGENTS.md` pointer.
- **Fallback, only if 302's unchanged and candidate arms do not differ:** pressure-test `bc-tdd` L4 before (current text) and after (candidate), on the model in the private pressure-test configuration, following `docs/guides/pressure-test-harness.md`. Grade a rule that only `mocking.md`'s opening holds, because line 92 already routes "a fake or a patch" to the anchored section: given an external HTTP API to fake, the agent shapes it as one function per operation ("Prefer SDK-style interfaces over generic fetchers"), not a conditional generic-fetch mock; also grade whether `mocking.md` was opened and when. Home fixture: a TypeScript web app calling a REST API; away fixture: a Python CLI calling a REST API, tested with pytest. Add a blind arm (no `bc-tdd`, concept hidden) as root `AGENTS.md` § Test asks, or record in the results why unchanged against candidate is the comparison that matters for a link rewrite (plan check, 2026-12-20).
- **Lint:** `python3 scripts/lint.py` exits 0 with no new ERROR or WARN against the baseline (2026-12-20 on `5aed405c`: exit 0, 0 ERROR, 56 WARN).

## State model

None: the change edits Markdown instructions; there is no state shared across writers, time, versions or machines.

## Assumptions (agent judgment, 2026-12-20)

- The rewritten wording in the table is the proposed moment; the builder may tighten phrasing but not change the moment without recording why.
- Line numbers may drift if items 308 or 311 land first; the builder locates each link by its quoted text. Item 308 edits `bc-design/body/SKILL.md` § Report, not line 12.
