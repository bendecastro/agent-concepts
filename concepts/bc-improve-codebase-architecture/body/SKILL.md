---
name: bc-improve-codebase-architecture
description: Scan a codebase for deep-module opportunities, present a visual temp-file report, recommend every strong candidate in order, then grill through the ones the owner picks for the bc planning loop.
disable-model-invocation: true
argument-hint: "[area/folder/problem]"
---

# Improve Codebase Architecture

**First tool call: check `.bc-agent/AGENTS.md` on its own.** Wait for the result to choose the layout; an absent file is not a stop.

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deeper, more testable, more agent-navigable modules. This is a planning/review tool, not an implementation sprint.

The `bc-codebase-design` vocabulary is fixed: **module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**. Use domain names from the project's glossary; respect its decision records.

## Find the project's paths

This skill names roles — glossary, decisions, research, ideas, work-drafts, work-dropped — not paths. Resolve each role from the "Where things go" table in the project's `.bc-agent/AGENTS.md`. When the project has no table, use its existing glossary, decisions and findings homes, including legacy paths where present. Do not invent scaffold roles. Check for the legacy observation files below before choosing the report surface.

## Projects without the table

Without a table, check for an existing legacy observation inbox or disposition ledger (`.bc-agent/research/architecture-observations.md`, `.bc-agent/research/architecture-review-dispositions.md`, or explicitly declared equivalents). Only when one is found, read `without-the-table.md`. If an inbox exists, before inspecting source use a shell filter to return only eligible entries up to the bound (default 10); never read the whole inbox and filter afterward.

## 1. Explore

Read the glossary and the decision records first, so candidates use the project's names and do not re-suggest a recorded rejection.

**With the table.** Observations other agents made between reviews are lines in the ideas file. Read the lines that name a module, seam or architecture friction, and the most recent `*-architecture-review/` folder in the research role, if any. Treat each observation as a hypothesis: verify its module, seam and evidence against the current tree before it can seed a candidate, and say in the report which observations you discarded and why. Why: an observation was true when written; the code may have moved since.

If the project has the table but still holds an old observation inbox (`.bc-agent/research/architecture-observations.md`) or disposition ledger (`.bc-agent/research/architecture-review-dispositions.md`): read both, add one ideas-file line for every inbox entry with `status: open` that has no terminal (`accepted`, `rejected`, `deferred`) row for the same identity and `source` in the ledger and whose `source` does not already appear in the ideas file, then add one dated note at the end of the old inbox saying its open entries were carried to the ideas file on that date. Leave both old files where they are, and tell the owner they exist and were carried over. Why the `source` check and the note: both files stay, so without them every later review would carry the same entries again; the inbox is append-only history, so a dated note is the allowed way to mark it. Why: the table retires these files, but deleting them would lose history the owner has not reviewed; carrying the open entries keeps them visible in the one place that now shows pending ideas.

Then explore organically for the friction signals in `bc-codebase-design` § Friction signals, confirming each with its deletion test: would deleting the suspected module concentrate complexity or merely move it? Concentration is a deepening signal.

## 2. Present candidates as a visual report

The owner needs a ranked, cited brief to decide what to explore. Default to standalone, self-contained HTML. Use the reader’s stated theme preference, if any.

Use another format if the reader cannot open HTML, asked for another format, or the result fits in a few lines. Say which reason applies in one line; keep the evidence and coverage gaps in the brief.

If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

For HTML, use the existing project or legacy report surface:

- **With the table**, save `report.html` in a new folder `<YYYY-MM-DD>-architecture-review/` under the research role, and commit it with a subject containing `architecture review` (for example `docs: architecture review of the report pipeline`). Why: the review is durable evidence that later work items point at, and the project's architecture-runway convention finds the last review by that commit subject.
- **Without the table but with a legacy observation file**, write HTML to a temp directory, never the repo: resolve `$TMPDIR`, then `/tmp`, then `%TEMP%` on Windows, and name it `architecture-review-<timestamp>.html`.
- **With neither**, present the candidates in chat; no temp report is required.
- For a file report, open it (`xdg-open`, `open`, or `start`) when possible and report the path.

Lead each card with the problem and the recommended direction; keep **module / interface / depth / seam** — those are this reader's words. One topic per card. Do not load `bc-plain-language`.

Each candidate card includes:

- **Files/modules involved**.
- **Problem** — why current structure causes friction.
- **Solution** — deepening direction in this project's vocabulary, not a full interface spec yet.
- **Benefits** — locality/leverage/testability.
- **Before/after diagram** — Mermaid for graph-shaped relationships, hand CSS/SVG where clearer.
- **Recommendation strength** — Strong / Worth exploring / Speculative.
- **Provenance** — for a card seeded by an observation, quote the observation (the ideas-file line, or without the table the inbox entry's exact `source` value) and every concrete evidence link it declares and you verified. A missing or unverified link invalidates the card: discard it with an explicit reason rather than silently omitting the link.

End with the recommendation: every Strong candidate, in the order to do them, each with a short reason for its place. Name the other candidates as not recommended yet. Where two Strong candidates rule each other out, recommend one of the pair and say why. With no Strong candidate, recommend none and say so. Then ask: **"Which of these should we take on? Reply `all` for every recommended one, or name the ones you want."** That ask is the last thing on the page. Do not implement yet. Why: the candidates are separate pieces of work, so recommending only one makes the owner ask for the rest.

## 3. Grill the chosen candidates

Take the chosen candidates in the recommended order. For each, run `bc-grilling` one question at a time to resolve constraints, dependencies, the deepened module shape, what sits behind the seam, and what tests survive; run `bc-domain-modeling` inline for terminology and decision records that crystallize.

If the owner rejects a candidate for a load-bearing reason, offer to record a decision record in the decisions role so future architecture reviews don't re-suggest it. Skip it for temporary "not now" reasons.

## 4. Record every finding

Load `bc-file-findings` and file as it says. If unavailable, wait for the owner’s pick and use the project’s existing findings home; without one, report the next action in chat. If the tracker is the work home, file the requested picks there. Add other issues, labels or comments only when requested. With the table, the fallback stays chosen → numbered items in work-drafts, rejected → work-dropped (archive placement per project work-item rules) with the owner’s reason, the rest → ideas lines. Number only from the main checkout; run `work_index.py --place`, `work_index.py` and `work_index.py --check`, then plan each filed item with `bc-draft-to-ready` in the same reply if installed. If the planner is missing, leave the drafts unplanned without `Planned:`, say so and name the Agent Concepts `bc-improve-codebase-architecture` pack.

What this review supplies to it:

- **Chosen** findings (`all` means every recommended one) get `Kind: architecture` and `Source: improve-codebase-architecture`, cite the report when there is one, and carry the grilling outcomes. Pass the grilling's settled answers to `bc-draft-to-ready` so the owner is not asked them again.
- With an ideas file, undecided findings (including discarded observations still worth watching) point at the report when there is one.
- When the review used an ideas file, delete each ideas line that seeded a chosen or rejected finding, in the same commit as its item; replace a line that seeded an "everything else" finding instead of adding a second line. Why: the ideas file lists only what is undecided, and a decided line left there would seed the next review again.

If the project has an ideas file, observations you make outside a review, in any later task, are also single lines there, naming the module, the seam and the evidence. Why: the next review reads them there, and the ideas file is the one place that shows what is undecided.

## Integration with bc skills

- Before `/bc-draft-to-ready`: use this when the next feature needs an architectural runway before slicing.
- After `bc-diagnosing-bugs`: use this when a bug fix reveals no correct regression-test seam.
- A chosen finding becomes a draft with a next action in the project’s work home. The default scaffolded planning handoff is to `/bc-draft-to-ready`; do not edit production code.

Inline how-it-works visuals outside this report → `bc-explain-visually`; this report keeps its own format.

For glossary discovery in legacy projects, follow `bc-domain-modeling`’s legacy glossary rule.
