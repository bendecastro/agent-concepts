# bc-setup-project: a missing shelf means migrate or ask, never drop

Why: In a project without `work/1-shelved/`, an agent asked to shelve ten drafts moved them to the dropped folder with the note "Shelved by the owner". The dashboard hid them as dropped, and restoring them took a hand-merged script upgrade.
Done when: the shelf rule in the scaffold (and every project copy that carries it) says that when work-shelved is missing, the agent runs the Shelved work migration or asks the owner, and never substitutes a drop; a pressure test on a project without a shelf shows the agent declining to drop.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection 2026-12-16, session shelf upgrade, proposal 3)

## Requirements

1. One sentence with its why, added to the "Only the owner can set drafts aside" rule in `concepts/bc-setup-project/body/scaffold.py` and to this repo's `.bc-agent/AGENTS.md`; point to MIGRATIONS.md § Shelved work.
2. The bc-pipeline-to-done shelving step (if it restates the rule) points to the same sentence instead of copying it.
3. One-off so far: note that in CONCEPT.md.

## Steps

- [ ] Add the sentence to the scaffold rule and the repo copy; update RELATIONSHIPS if an edge changes.
- [ ] Pressure-test on a fixture without `work/1-shelved/` (without and with the clause), record the run, then deploy and log.

## Outcome

Dropped 2026-12-16 in the owner's planning triage: one-off, one mechanical sentence; carried by 274-one-sentence-rules-batch with a reading check.
