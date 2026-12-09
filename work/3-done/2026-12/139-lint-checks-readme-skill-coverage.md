# Lint checks the README and workflows guide cover every skill

Why: three deployed skills had no row in the README's "The skills, stage by stage" table (`bc-file-findings` and `bc-safe-runs` since 2026-11-28, `bc-audit-tests-and-ci` since 2026-12-08) until the owner noticed; the new slash-command skill also had no `docs/guides/workflows.md` section. `scripts/lint.py` checks `index.md` against `concepts/` but not these two pages.
Done when: `scripts/lint.py` reports an ERROR naming the concept when a deployed concept (one with `body/SKILL.md` whose `CONCEPT.md` is not `deployed: no`) has no row linking `concepts/<name>/body/SKILL.md` in the README skills table, or when such a skill's SKILL.md sets `disable-model-invocation: true` and `docs/guides/workflows.md` has no `###` heading naming it; lint passes on master after the missing `bc-pipeline-to-done` workflows section is written.
Stage: now
Blocked by: nothing
Kind: tests
Source: self-improve (report on the owner's machine, 2026-12-09 agent-concepts release 0.11.0 session, proposal 1)
Planned: self-improve 2026-12-09
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium (fix rounds: same route; parent: one migration grep fix and the scope cut)
Review: pass on the scope the first review approved (review: no findings on 139; re-reviews 1 and 2 blocked on HTML-comment handling, which was cut from scope by owner choice).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (897 passed, 5 skipped, 69 subtests passed) on tree e84f2cce, 2026-12-09.
Rounds: 2 blocking reviews; stop rule fired; owner chose to cut scope
Reviewed by: pi · anthropic/claude-opus-5-5:medium (review); openai-codex/gpt-6.2-sol:high (re-reviews 1 and 2)

## Requirements

1. **README rows.** Lint reads README.md between the `### The skills, stage by stage` heading and the next `## ` heading and fails for every deployed concept without a table row linking its `body/SKILL.md`.
2. **Workflows sections.** For each deployed skill with `disable-model-invocation: true` in its SKILL.md frontmatter, lint fails unless a `###` heading in `docs/guides/workflows.md` contains the skill name as a whole word (headings like "bc-find-bugs and bc-council-find-bugs" cover both names).
3. **Fix the current miss.** Add a `### bc-pipeline-to-done` section to `docs/guides/workflows.md` in the same shape as its neighbours (When, Start, What it asks, What you get, What gets filed or equivalent, Example), written from the skill body, in the section that fits it, and list it in the "When to run what" table. Timing is an event or sign, never a calendar interval. Link the README row's "How it starts" cell to it.
4. Lint runtime grows by well under a second.

### Testing decisions

- Unit tests in `scripts/tests/` with a temporary workspace: a deployed concept missing from the README table fails naming it; a `deployed: no` concept does not; a slash-only skill without a workflows heading fails; one covered by a combined heading passes. Watch each fail first.

### Out of scope

- Checking row wording or which table section a skill sits in.

## Steps

- [x] Add the two lint checks with their tests, write the `bc-pipeline-to-done` workflows section, and confirm lint is clean on the tree.

## Replan notes

### 2026-12-09

- Trigger: re-review 1 found that a README row or workflows heading wrapped in an HTML comment still satisfied the check (hidden from readers). Fix round 2 strips HTML comments; re-review 2 found that an inline-code literal `<!--` with no later `-->` then deletes everything to the end of the file, so valid rows and headings are reported missing. Outcome needed: hidden documentation never counts, and visible documentation is never discarded.
- Owner's choice: 1, cut scope to the fence-only scan; HTML-commented docs are a stated limit.
- Expected change: either cut scope back to the fence-only scan the first review approved (HTML-commented docs become a stated limit), or parse Markdown comments properly (inline code first) with tests for both sequences.

## Outcome

`scripts/lint.py` fails when a deployed skill has no row in the README skills table, or a slash-command-only skill has no `###` heading in `docs/guides/workflows.md` (fenced code is ignored). On first run it found two more misses, `bc-pipeline-to-done` (no workflows section, now written) and `bc-durable-subagents` (no README row, now added). Known limit, by owner choice after the stop rule fired: a row or heading inside an HTML comment still counts. Stripping comments was tried and broke on an inline-code `<!--` (see Replan notes).
