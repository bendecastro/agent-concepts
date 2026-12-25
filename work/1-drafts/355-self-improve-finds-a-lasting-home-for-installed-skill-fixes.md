# A lesson about an installed skill is fixed where the fix lasts

Why: asked to apply a lesson about a wrong command in someone else's installed skill, `bc-self-improve` edited the installed copy, which the next update overwrites. With everything installed it stopped instead, but offered no lasting place for the fix.
Done when: without the skill's source at hand, the agent applies the lesson as a project rule or prepares an upstream report, and never edits the installed copy; with the source at hand, it edits the source.
Stage: next
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a developer who installed a public skill with `npx skills` and corrects it once; the correction is still there after the next update.

## Evidence

The `home` case in `docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md` (arrives with item 352): 0 of 2 runs passed in every arm, including kernel, companions and repository copy together. It is a defect of the skill, not a missing part. The example skill was a third party's; a skill whose source is in the open checkout was not tested.

## For planning

- The passage is "Every proposal names its home" in `concepts/bc-self-improve/body/SKILL.md`: its homes assume this repository's workspace.
- The trial's prompt limited work to the lab project, and the installed skill sat outside it. That may explain the runs that stopped; use a fixture without that limit.

## Steps

- [ ] needs planning

## Outcome
