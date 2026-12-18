---
name: bc-naming-things
description: Choose clear domain and public code names within the project's conventions and language idioms. Use when those names are first introduced or when asked to audit or rename existing names. Not for local variables or one-line fixes.
---

# Naming Things

Apply these rules when choosing domain and public code names: pipeline steps, job/card classes, states, ids, config keys, files, ledgers, timers/services, glossary terms, modules, public functions and CLI flags.

- **When you choose fresh names** (not dictated by the user): pick clear names using the rules below, record them as described under Record the choice, and list them in your reply — do not pause to ask for naming approval.
- **When the user explicitly dictates a name that breaks a rule** (clashes with an established glossary meaning, names a provider/tool/verdict inaccurately, or embeds a mutable name in derived IDs or hash inputs without an alias reader): **never silently write persisted files, records, IDs, or hashes with that name**, even under hurry pressure or "don't wait for approval". Stop before the first persisted write, state each clash and the rename cost, propose a clearer verb-object name and a separate stable ID (kept out of mutable spellings), list the conceptual `Saved in:` categories, and wait for confirmation. In a non-interactive run where no user can reply, write that case and proposed names in your output and make no persisted writes. Why: once a broken spelling lands in ledgers, job IDs, or hash inputs, fixing it costs a migration instead of a one-minute check.

## New names

Read the project's glossary before choosing words. Apply the rules below and the cold-read test before the first persisted write. Load `bc-domain-modeling` for glossary persistence, conflicting terms and ADR decisions; its reconciliation contract still applies, rather than silently overriding an established term.

| Rule | Bad → good | Why |
|---|---|---|
| One name, one job; split a class reused for another job. | `ReportJob` for building and exporting reports → `BuildReportJob` / `ExportReportJob` | Shared names hide different responsibilities. |
| One word, one meaning project-wide; check the glossary before adopting a word. | `contract` for acceptance and billing → `acceptance-criteria` / `billing-agreement` | Overloaded words make correct reasoning depend on hidden context. |
| Steps are verb-object and name their output; reserve `review` for a verdict. | `order-review` drafting replies → `draft-replies` | The name should predict the result, not imply a verdict that never happens. |
| Name what it does, not who triggers/runs it or the current tool, harness or provider. | `tool-refresh` → `refresh-catalog` | Implementations and operators change without changing the job. |
| Each state covers exactly one state; states partition the lifecycle. | `Shipping` including shipped → `shipping-in-progress` / `shipped-awaiting-confirmation` | Overlapping states obscure valid transitions. |
| Avoid jargon/metaphor needing decoding; be grep-friendly. | `pulse` → `collect-usage-metrics` | Readers and searches should find the same concept without translation. |
| Use the same word in code, config, timers, docs and UI labels. | `sync` / `pull` / `import` for one job → `import-orders` everywhere | Parallel vocabularies break discoverability. |
| List and settle persisted names before the first write; avoid mutable names in derived ids/hashes unless an alias reader is planned. | hash input `current-step-name` → stable `step-id` | Persisted spellings are expensive to change, not cosmetic labels. |

**Cold-read test:** can a newcomer guess the input, output and verdict/result from the name alone? Bad `bc-triage` → good `classify-tickets`. Why: this catches names that sound plausible only after an explanation.

## Record the choice

Give a new domain term others will encounter a glossary entry with its meaning under `bc-domain-modeling`'s rules. Ordinary public symbols rely on their declarations; internal helpers need no glossary entry.

When a persisted name constrains later renames, record a `Saved in:` note with the choice (in the glossary entry for a domain term, otherwise in the handoff). List conceptual surfaces only: `job ids; ledger filename; config key; state value; hash input`. Mark the name **expensive to change** so a future renamer can see the cost. No file paths, module names or literal keys in the glossary. If exact locations are useful, put them in a code comment beside the name's single source of truth, not in the glossary.

Example: **Reply draft** — A suggested reply awaiting review before delivery. **Saved in:** job ids; ledger filename. **Expensive to change.**

## Audit or rename

Load [rename-recipe.md](rename-recipe.md) only for an existing-project audit or rename. Audit first and propose a rename map; execute only within the requested scope.
