---
test_kind: pressure
test_status: pass # 2026-12-22 item 322: incoming job packet review only; body unchanged
tested: 2026-12-22
deployed: 2026-10-26
---
# Concept: bc-codebase-docs

Model-invoked discipline for source-tree documentation: one home per
fact, current-state writing, tutorial vs reference, and a same-change
update of the owning README or existing docs page. It is the portable
half of how DeepSeek Harness keeps documentation truthful, cut to the
delta over this workspace.

## Design decisions

2026-12-22 · Item 322: Deliver disciplines by job; the code review contract stands alone.

- From `bc-explain-visually` (loads): adds the placement rules to the visual documentation pack.
- From `bc-explain-visually` (depends_on_contract): unchanged: durable source-tree docs.
- To `bc-explain-visually` (loads): unchanged: how-it-works pages.
- From `bc-ready-to-done` (loads): builder, not reviewer, gets the docs skill.
- From `bc-code-review` (loads): unchanged: the diff touches a README, docs page, architecture page or contract JSDoc.

- **Named `bc-codebase-docs`, not `dsh-doc-standards`.** The job is a
  corpus (source-tree maintainer docs), not a vendor skill name.
  Parallel to `bc-codebase-design`.
- **Source-tree only.** README, existing `docs/`, architecture pages,
  JSDoc. `.bc-agent/` already has placement via `bc-setup-project`. One
  skill over both trees would recreate the duplication this concept
  exists to stop.
- **No new `docs/` tree.** `bc-setup-project` already tells agents not to
  invent `docs/`-style notes unless asked. This skill must not become
  the excuse that creates one.
- **High ADR bar kept.** DeepSeek requires an Agent Note on every
  non-trivial change. `bc-domain-modeling` refuses a directory of trivial
  ADRs so the load-bearing ones stay visible. That default was grilled
  and rejected. This skill points at the existing bar; it does not
  add a note-every-change gate.
- **Placement + truthful writing, not the DSH trio.** Adopted: one
  home per fact, tutorial vs reference, current-state not history, no
  session/PR vantage, same-change sync. Left out: the full CoT leakage
  taxonomy, the JSDoc coverage matrix, bilingual pairing, word
  budgets, type-equiv verifiers, and generated-catalog machinery.
- **Same-change is a human rule, not a script.** We have no
  implementation↔docs checker today. The portable idea is "update the
  page that already describes this behavior in the same change."
  Shipping their TypeScript gates would be a product, not a couple of
  ideas.
- **Model-invoked.** Same shape as `bc-plain-language` / `bc-code-review`.
  You should not need a slash command to put a fact in the right home.
- **"User asked" is not `docs/foo.md` (2026-08-18).** First pressure run created `docs/cli.md` because the body said "or the user asks." Tightened to: a single-file / short-on-time ask updates the existing owner; a docs *tree* request names more than one page. Same run deleted a vault page to satisfy one-home; the inversion now forbids edit/move/delete of `.bc-agent/`.
- **Pointers and note ideas unparked 2026-08-18.** `bc-code-review` Standards
  loads this skill when the diff touches source-tree docs.
  `bc-setup-project` points new/upgraded code wikis at it and keeps it off
  the vault. `bc-domain-modeling` took the two note ideas (alternatives +
  supersede) without adopting notes-every-change.
- **Citation, not a vendored clone.** The harness is MIT, but the
  useful extract is a handful of rules. `docs/research/raw/ingested/deepseek-harness/`
  is a pointer at the commit we read, not a second copy of `dsh`.

- **Live status: pointer, not copy (2026-10-26).** A measured value
  (rank, counts, published/held, state-change dates) has its home in the
  measuring system; docs name the source and how to read it, never the
  value, even dated. The only exception is an append-only log the project
  already keeps for dated history. Origin: in a separate project, four
  hand-written docs kept saying two published items were "not yet visible" for
  days after the metrics recorded a rank, and agents repeated it as fact.
  Scoped to this skill only; the owner chose not to add a kernel-wide
  read/write rule for memory, handoffs or digests.
- **Run timing reports behavior, not policy.** This skill documents when
  something runs or needs running; it does not choose a cadence for a check.
  Cadence design remains with `bc-audit-tests-and-ci` and
  `bc-performance-guardrails`.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
  at commit `99f6f02fecdb7dff40c3fbc9470f5907c29f74ca` (MIT).
- Primary files read: `docs/AGENTS.md` (tier taxonomy, one home per
  fact, current-state writing), `docs/i18n/README.md` (pairing
  inspected, not adopted), `.agents/notes/README.md` (notes-every-change
  and lifecycle inspected; gate rejected),
  `.agents/skills/dsh-doc-standards/SKILL.md`,
  `.agents/skills/dsh-prose-standard/SKILL.md`,
  `.agents/skills/dsh-trim-cot-leakage/SKILL.md`.
- [docs/research/raw/ingested/deepseek-harness/SOURCE.md](../../docs/research/raw/ingested/deepseek-harness/SOURCE.md)
  — citation record; no skill bodies vendored.
- `concepts/bc-prompting-agents/body/SKILL.md` — altitude, explain-the-why,
  gates only for rationalization.
- Owner review of [“When to run what”](../../docs/guides/workflows.md#when-to-run-what),
  2026-12-08: the table inherited calendar intervals that no skill or tool
  set. The guide replaced those intervals with triggers in `f56a34fc`.
- Local overlaps that were *not* duplicated: `bc-setup-project` (wiki
  placement), `bc-domain-modeling` (ADR bar), `bc-plain-language`
  (human-facing prose).

## Tests

`tests/pressure-codebase-docs.md` — discipline-enforcing, so the test
gate applies before deploy. Attacks the predictable excuses: invent a
`docs/` tree, skip the README update, narrate the PR, apply the skill
to `.bc-agent/`, dump rationale to dodge the ADR bar, and (check 7)
copy a dated live-status value into the README.

**Run 2026-08-18 in headless Pi (Grok 4.6, low thinking) against isolated
fixture copies: FAIL 4/6, then PASS 6/6 after a two-line tune.** Load-bearing
checks 1, 2, and 4 held on the rerun. Soft note in the test file: check 4
edited `AGENTS.md` to drop a vault pointer.

**Run 2026-10-26 (same harness), live-status row: PASS 7/7, then PASS 8/8
after a review-driven tune** (checks 1–7 plus probe 7b, pointer-plus-claim).
Load-bearing checks 1, 2, 4 and 7 held.

**Run 2026-12-08 (Terra low): PASS 8/8** after shortening the live-status
incident in the entry. See [trim regression](tests/pressure-trim-results-2026-12-08.md).

**Run 2026-12-10 (Terra low), run timing: both fixtures failed blind and
passed with the rule** (1/4 → 4/4 checks on each). See [run-timing results](tests/pressure-run-timing-results-2026-12-10.md).

## Deploy targets

Deployed 2026-08-18 via `scripts/deploy-local-skills.py`, all three relative
symlinks verified to resolve to `body/`:

- Shared bus: `~/.agents/skills/bc-codebase-docs`
- Pi: `~/.pi/agent/skills/bc-codebase-docs`
- Claude Code: `~/.claude/skills/bc-codebase-docs`

Other harnesses: manual bootstrap; see `../../docs/guides/harnesses.md`.
