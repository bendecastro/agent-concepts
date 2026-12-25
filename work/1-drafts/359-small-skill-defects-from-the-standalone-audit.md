# Small skill defects found by the standalone audit

Why: the audit of skills without the kernel found nine defects that exist with everything installed too, and four small gaps it had missed. None fitted that item.
Done when: each line below is fixed, or closed with a reason.
Stage: next
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a user in a linked worktree whose council run stops on a copy; a wiki user without that one model provider.

## Evidence

Current lines for the first nine are in `docs/research/2026-12-25-skills-without-kernel/final-state.tsv`.

Defects with any install:

- `bc-council-chain` `SKILL.md:33` copies to a path under `.git/`; in a linked worktree `.git` is a file.
- `bc-design` `SKILL.md:28`: the rules copied into a worker's task link to pages the worker cannot open.
- `bc-idea-to-draft` `OUT-OF-SCOPE.md:30` tells every project to use a folder that `SKILL.md` allows only where it already exists.
- `bc-ready-to-done` `review-contract.md:41` calls every work-folder edit in a builder's diff scope creep, but `source-work-items.md:55` tells the builder to tick its step and regenerate the index. In the 0.21.0 end-to-end test a reviewer blocked on that tick, which cost one more review. Say that this tick and the index are expected.
- `bc-setup-project` `MIGRATIONS.md:466` uses `--qmd-entry`, which `wiki_lint.py` no longer has, and names a concept that is not in this repository.
- `bc-setup-project` `MIGRATIONS.md:529` describes personal projects.
- `bc-teach` `GLOSSARY-FORMAT.md:4` contradicts `HOSTING.md` on where a hybrid project's glossary is.
- `bc-to-tickets` `SKILL.md:19` uses the label `ready-for-agent` without checking that it exists.
- `bc-wiki-maintain` `runner/run-promotion.sh:176` fixes one model, so a user without that provider cannot promote.
- `bc-work-sync` `SKILL.md:67,75` sends a reviewer a diff but no review criteria.

Gaps the audit missed, all minor:

- `bc-improve-codebase-architecture` `SKILL.md:69` and `bc-prototype` `SKILL.md:43`: the fallback for a missing filing skill ends at `bc-draft-to-ready`, also missing, and names no install.
- `bc-setup-project` `SKILL.md:162` recommends five commands outside its pack without saying they need installing.
- `bc-tdd` `SKILL.md:113` tells a delegated child to record its plan in a project note or commit message. A drain builder may do neither; name its handoff too. No harm seen in 8 builder runs.
- The five renamed skills, installed alone, load a skill that is not there and do not say what to install.

## Steps

- [ ] needs planning

## Outcome
