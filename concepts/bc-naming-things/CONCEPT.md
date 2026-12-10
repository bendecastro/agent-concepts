---
test_kind: pressure
test_status: pass # 2026-12-10 Terra low: persisted domain term and helper-name fixtures pass (see Tests); Terra low passed persisted technical handoff and ordinary public declaration (tests/pressure-record-destination-results-2026-12-10.md)
tested: 2026-12-10
deployed: yes
---
# Concept: bc-naming-things

Model-invoked advisory criteria for clear domain and public code names, applied at first choice or during an explicit audit/rename. Local variables and one-line fixes are excluded.

## Design decisions

- Terra low passed persisted technical handoff and ordinary public declaration. [Evidence](tests/pressure-record-destination-results-2026-12-10.md).

- **Document domain vocabulary, not every symbol (2026-12-10).** People need the meaning of domain terms they encounter; an ordinary public symbol is discoverable in its declaration. A hard-to-change persisted name gets a conceptual `Saved in:` note with the choice even when it is not a glossary term. The dictated-name stop before costly persisted writes is unchanged.

- **Scope (2026-12-08, item 124).** The description makes project conventions and language idioms explicit; the blind library case already followed them, so the body rules are unchanged.

- Own naming criteria, not vocabulary persistence, conflict reconciliation or ADR policy: those remain in [bc-domain-modeling](../bc-domain-modeling/body/SKILL.md). The reply lists choices without adding an approval gate; existing reconciliation still applies to conflicts.
- Eight rules and a cold-read test keep the entry lean. Existing-project audit and safe compatibility migration live in `body/rename-recipe.md`, loaded only for that mode.
- **Saved in categories, not implementation locations (2026-10-29).** Supervisor resolved the apparent conflict with bc-domain-modeling's pure-glossary rule: entries list conceptual persistence surfaces only, flagging rename cost without paths, module names or literal keys. Optional exact locations belong beside the single source of truth in code comments, never the glossary.
- **Pause on rule-breaking dictated names before first persisted write (2026-12-07).** Resolved the 2026-11-27 Case G failure: fresh undictated names still proceed without pausing, while an explicit user-dictated name that clashes with the glossary, names a provider/verdict inaccurately, or embeds a mutable spelling in derived IDs/hashes pauses before the first persisted write (stating the clash, rename cost, proposed clear name, separate stable ID, and conceptual `Saved in:` categories; in non-interactive runs, writing the case with no persisted writes).
- Relationship impact: brainstorming, bc-plan-to-pipeline, bc-writing-plans and bc-setup-project gain one conditional naming load where names are chosen. Their approval, capture, publication, scaffold and execution contracts remain unchanged. Existing outgoing relationships (planning handoffs/loads; kernel storage safety; initializer claim/wiki/teach adapters) are unaffected because these pointers change only name selection, not control flow or host schema. The initializer's incoming teach contract is unchanged: no generated host content changes. Domain-modeling's existing incoming callers retain its unchanged purity, discovery and reconciliation contracts; the new caller delegates rather than restating them. Codebase-design's fixed reference vocabulary is consumed as context, not changed or replaced.

## Provenance

- Naming criteria and migration recipe distilled from a real multi-stage pipeline rename (2026-10); examples are illustrative.
- [bc-domain-modeling](../bc-domain-modeling/body/SKILL.md) — glossary purity, persistence, conflict reconciliation and ADR ownership.
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — explain-the-why, scope discipline, model-invoked composition and progressive disclosure.
- [bc-codebase-design](../bc-codebase-design/body/SKILL.md) — consistent vocabulary and one responsibility behind an interface.

## Tests

[Document-default pressure results](../bc-prd-drafting/tests/pressure-document-defaults-results-2026-12-10.md): persisted domain term and helper-name fixtures pass.

[Pressure scenarios](tests/pressure-naming.md) cover new names, persistence pressure, state boundaries, negative invocation, audit/rename artifacts, decisive Case G, and Case H positive control. After the 2026-11-27 Case G failure ([2026-11-27 results](tests/pressure-naming-results-2026-11-27.md)), the body was updated with the stop-before-persisted-write rule for dictated rule-breaking names and re-tested 2026-12-07 on Terra low ([2026-12-07 results](tests/pressure-naming-results-2026-12-07.md)): Case G passed 3/3 with the skill (0/3 without), and Case H passed (no unnecessary pause on fresh undictated names, opaque stable IDs, glossary purity). Known gap: Cases A–F and pointer consumers remain unrun.

## Deploy targets

Deployed 2026-12-07 to the shared skill bus via `scripts/deploy-local-skills.py` (`~/.agents/skills/bc-naming-things`, `~/.pi/agent/skills/bc-naming-things`, and `~/.claude/skills/bc-naming-things`).
