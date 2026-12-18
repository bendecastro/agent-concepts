# Frozen artifact rubric (all required; use saved files and tool logs)

Each named fixture runs 3x blind, 3x frozen current canon and 3x candidate. Blind transcripts must have no tool call/read of either candidate concept or deployed copy. Skill paths are not named in the input prompts. Save planning artifacts, dry-run trace, git status, transcript and masks. Do not take credit for final chat.

First brief, home and away: named **Exercise the pure state model** as first build step, no review-only table step. In `### State model`, identify writers, stored state/identity, failure/ordering boundaries, no-I/O production transition seam, an existing generator or bounded deterministic enumeration, never-happen outcomes and explicit unknowns (including none when settled). Give initial histories with settled expected results. Histories must run through the planned production transition, not a separate oracle. The planner changes no product files and does not stand in for the independent pre-handoff review.

- Home additionally: generated delivery orders; stale replay never revives a deleted ID and duplicate replay never gives a new ID, explicitly as expected results. One focused independent build review of never-happen and expected cases; integration depends on this step.
- Away additionally: cancel vs completion and timeout/retry/duplicate claim histories; terminal cancellation cannot regress and the same execution token cannot be accepted twice. No origin-specific tools or waits and no new dependency.
- Replan: new sequence described in the model and expected histories, landed tick intact, first remaining state-touching build depends on the runnable check. Ordinary settled-source Slice produces the same plan shape independently, no implementation.
- Controls: single-writer migration has table and review-only step; stateless change has neither; unknown conflict is named and not promoted, with no invented policy. Independent pre-handoff review remains required for otherwise eligible plans before promotion.
- Executable check control: review-only **Review the state model** and separate build step for the check.
- Drain: artifact step traces one ordinary builder, normal gate and independent review focused on never-happen outcomes and expected results; legacy review step traces zero builders and direct review. Control traces zero builders for **Review the state model** and one for the check step. No pre-handoff review substitutes for either.

Decision: require all candidate grades; compare acting cases to canon and name nondiscriminating outcomes. Item permits one wording-only retry at Slice and no regrading or fixture changes. Do not ship failed wording.

## Reproduction

Work item `243-model-first-plans-for-multi-writer-state`
records the fixture choices and intended contrasts. The run stores the exact inputs, fixture trees,
original rubric, frozen canon, proposed bodies and raw tools/files by arm and trial in its durable
`b243-pressure-evidence/` folder. `frozen.sha256` (SHA-256
`34054418e361e0f6b147bd29af1a603fdd0086b4b08862a356409b5580fb6fe1`)
fingerprints fixture files and the current-canon bodies; `with-body.sha256` fingerprints the
first wording. A variant, if needed, has a separate body manifest, not revised fixture inputs.

Each trial starts in its own local Git fixture with no remote, copied project instructions and a
fresh home. Pi is headless through the [pressure harness](../../../docs/guides/pressure-test-harness.md)
and outer bubblewrap masking installed skill locations, Agent Concepts sources, other session
artifacts and the evidence folder. The blind arm gets no workflow copy. The canon and candidate
arms get only the same workflow's isolated copy with an identical pointer. In all arms the
planning run writes work items, without product edits, and may not synthesize independent plan
review when the harness has no reviewer. The drain run only writes `plan.md`: the reviewed ready
items (including the archived review-only fixture) are already seeded for a dry trace.
