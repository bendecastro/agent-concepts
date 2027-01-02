---
name: bc-domain-modeling
description: Actively build and sharpen a project's domain model — challenge terms against the glossary, stress-test with edge cases, and update the glossary and ADRs inline. Use when terminology is vague or a hard design decision needs recording.
---

# Domain Modeling

Actively build and refine the project's domain model. This runs *during* design and grilling — it is not passive note-taking after the fact. A shared language is the payoff: consistent terms make variables, functions, and files self-consistent, make the codebase easier for an agent to navigate, and cut the tokens everyone spends decoding jargon.

## Challenge the language
When the user — or the code — uses a vague or conflicting term, surface the discrepancy *immediately* and propose one precise canonical name. If the glossary already defines a term one way and the user means another, stop and reconcile it rather than letting both meanings run. If nobody can answer, leave the defined term as it is and record the conflict with your proposed resolution in a project note, not just in chat.

## Stress-test with scenarios
Don't accept abstract relationships at face value. Invent concrete edge cases to probe concept boundaries until the meaning is forced to be precise.

## Cross-reference reality
When stated domain logic contradicts how the code actually behaves, flag the contradiction and resolve it — don't paper over it.

## Capture decisions immediately — don't batch

Vocabulary goes to the project's glossary role and decision records to its decisions role. Resolve both from the "Where things go" table in the project's `.bc-agent/AGENTS.md`. Without that table, the glossary is `docs/glossary.md` and decision records go in `.bc-agent/decisions/` when it exists, otherwise `docs/adr/`; in a `bc-setup-project` vault, follow the vault's own `.bc-agent/AGENTS.md` and, where its `references/teach-skill.md` adapter is valid, the Glossary section that adapter names, which `bc-teach` owns.

In a hybrid project with the table, `bc-teach` also uses the glossary role to add the terms a learner needs. Add and sharpen project terms there, but ask before removing or redefining a term you did not add this session. Why: a learner term may look redundant to the project and still be one the owner is studying; one shared file keeps one vocabulary only if neither side silently overwrites the other.

- **The glossary** is a **pure glossary**: canonical terms and their meanings, stripped of implementation detail, file paths, or specs. Update it the moment a term crystallizes, not at the end.
- **Multi-context systems:** put a `glossary-map.md` at the root pointing to a `glossary.md` inside each bounded context (e.g. `src/ordering/glossary.md`).

- **Legacy glossary:** use the project’s existing glossary as it is, including `CONTEXT.md` or another established glossary file when there is no mapped role. Add terms there. If the filename blocks people from finding the glossary, record a specific proposed name and why in the handoff. Otherwise propose a rename only when asked. Do not rename until the user explicitly agrees; saying the standard file is `docs/glossary.md` is not agreement. Never create a second glossary: one vocabulary needs one authoritative home.

## ADRs — a deliberately high bar
Write an Architecture Decision Record in the decisions role only when **all three** hold:
1. the decision is costly to reverse,
2. it would puzzle a future reader without the rationale, and
3. real trade-offs shaped it.

Otherwise skip the ADR and keep moving — not every decision earns one, and a directory full of trivial ADRs is noise that hides the load-bearing ones.

When you *do* write one, record the genuine alternatives and why each lost. Why: the chosen answer is cheap to reconstruct from the code; what you gave up is not.

Never rewrite an accepted ADR into a different decision. Write a new one, mark the old `Superseded`, and cross-link both. Updating shipped facts (paths, names, defaults) in place is required, not forbidden. Why: a silent rewrite erases the old rationale, and a future reader cannot see what was rejected or why the reversal happened.
