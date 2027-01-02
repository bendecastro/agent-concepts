# Reading check: a skill's reader may have only that skill — 2026-12-25

Note (in [SKILL.md](../body/SKILL.md) § Skill composition and invocation boundaries): "A skill's reader may have only that skill. A pointer to another skill's file or rule works for them only if the declared pack includes it, or the text beside it carries a short fallback."

Is it true? Checked against the [install audit](../../../docs/research/2026-12-25-skills-without-kernel/README.md) and the repairs that followed:

- **Pointer outside the pack.** The `bc-optimize-code` pack lacked the two `bc-performance-guardrails` guides the skill named, so even a pack user could not open them. The note says such a pointer does not work. Correct.
- **Pointer inside the pack.** `bc-optimize-code` now declares that skill, and its [pack runs](../../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md) read the companion. Correct.
- **Pointer with a fallback.** Installed alone, the same skill set an effort limit without the guides in 2 of 2 runs. Correct.
- **Someone writing one prompt, not a skill suite.** The note sits in the section on skill suites and speaks of declared packs, so it asks nothing of them. Correct.

Why a reading check: the note states a fact and requires nothing. If it becomes a rule that needs judgment, it needs a pressure test. The rule for authors in this repository is in the root [AGENTS.md](../../../AGENTS.md), "Write skills for use without the kernel, other skills or a checkout".

Result: pass. This is a reading check, not a model run.
