---
test_kind: pressure
test_status: partial # 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-18 seam confirmation before publishing (87a9dcb4) FAILS on the fallback model (partial kept by driver decision 2026-12-18 pending retest on the configured model; see work/0-ideas.md): published without confirming seams 0/3 (blind 0/1); template, no interview and no ready-for-agent held 4/4; Haiku 5.5 low, Codex quota out (tests/pressure-post-test-edits-results-2026-12-18.md); prior: 2026-07-16 PASS (Grok); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-to-spec

User-invoked orchestrator that turns the current conversation + codebase understanding into the project’s PRD-format spec and publishes it as a **GitHub parent issue**. No interview — pure synthesis of what's already been discussed; resolve vague scope with `bc-grilling` + `bc-domain-modeling` first. The parent PRD is a coordination artifact; `ready-for-agent` is reserved for implementation slices.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-prd-drafting` (loads): unaffected; drafting the PRD before publication.
- To `bc-draft-to-ready` (hands_off): new for creating implementation slices.
- To `bc-to-tickets` (hands_off): new for creating implementation slices.

- **Thin wrapper over `bc-prd-drafting` (refactor 2026-06-20).** The PRD writing behavior — synthesize-not-interview, seam-first, the template, no-stale-specifics — was extracted into the model-invoked `bc-prd-drafting` discipline so `bc-draft-to-ready` can reuse it without orchestrator-calls-orchestrator. `bc-to-spec` is now: run `/bc-prd-drafting` → publish. The former `/to-prd` compatibility alias was removed 2026-09-27. Behavior preserved, relocated.
- **GitHub tracker baked in** (user's decision). Upstream defers the tracker vocabulary to a `setup-matt-pocock-skills` configuration step; we hard-wire GitHub via `gh` so there's no per-repo setup skill to port. Parent PRDs are intentionally not `ready-for-agent`; switching trackers later means editing the publish step in this body.
- **No interview, by contract.** `bc-to-spec` deliberately doesn't grill — use `bc-grilling` + `bc-domain-modeling` first when scope is vague. The stateful `grill-me` wrapper was removed 2026-09-27; the underlying disciplines remain directly usable.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — original `to-prd` body and template (the writing half now lives in `bc-prd-drafting`).
- Matt Pocock upstream `skills/engineering/to-spec/SKILL.md` at `391a2701dd948f94f56a39f753f8eea9a859c87` — current public name and behavior. https://github.com/mattpocock/skills/blob/391a2701dd948f94f56a39f753f8eea9a859c87/skills/engineering/to-spec/SKILL.md
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's `/write-a-prd` planning step.
- `concepts/bc-prd-drafting/` — the extracted drafting discipline this orchestrator wraps.

## Tests

2026-12-18: [post-test rule branches](tests/pressure-post-test-edits-results-2026-12-18.md), Haiku 5.5 low (Codex quota fallback): the seam-confirmation branch **fails** (0/3 with the skill, 0/1 blind; every run published without asking). The older checks held. Reported for a follow-up item; the body is unchanged.

`tests/scenario.md` — process scenario verifying no-interview synthesis, seam-check-before-write, the template sections, and unlabeled `gh issue create` PRD-parent publication. Process orchestrator (lower silent-failure risk than the gate skills); pressure-tested 2026-07-16 **PASS** (Grok).

## Deploy targets

- Canonical deploy: `bc-to-spec`; the former `to-prd` compatibility alias was removed 2026-09-27.
- Claude Code: `~/.claude/skills/bc-to-spec` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Standalone use

2026-12-25 · Without its companions the skill stops and names its pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
