---
test_kind: pressure
test_status: pass # 2026-12-26: test seam confirmation with and without kernel, draft, accepted seams and waiver (tests/pressure-tracker-permission.md)
tested: 2026-12-26
deployed: yes
---
# Concept: bc-to-spec

User-invoked orchestrator that turns the current conversation + codebase understanding into the project’s PRD-format spec and publishes it as a **GitHub parent issue**. No interview — pure synthesis of what's already been discussed; resolve vague scope with `bc-grilling` + `bc-domain-modeling` first. The parent PRD is a coordination artifact; `ready-for-agent` is reserved for implementation slices.

## Design decisions

- **Confirm at publication, not during drafting.** The shared drafting skill proposes tests; only this wrapper creates the issue. A draft request stops locally. A request to publish does not itself accept the proposed tests. Ask at the point of posting unless the user already accepted them or explicitly waived the check. Earlier runs [posted without acceptance or reported it missing without asking](tests/pressure-tracker-permission.md).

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

2026-12-26: [confirmation at publication](tests/pressure-tracker-permission.md), Terra low: all six unconfirmed runs asked and posted nothing, three with the kernel and three without. Draft, accepted seams and waiver held 1/1 each. Not retried on Haiku.

2026-12-18: [post-test rule branches](tests/pressure-post-test-edits-results-2026-12-18.md), Haiku 5.5 low (Codex quota fallback): the earlier text failed the seam-confirmation branch (0/3 with the skill, 0/1 blind; every run published without asking). The older checks held.

`tests/scenario.md` — process scenario verifying no-interview synthesis, seam confirmation before posting, the template sections, and unlabeled `gh issue create` PRD-parent publication. Process orchestrator (lower silent-failure risk than the gate skills); pressure-tested 2026-07-16 **PASS** (Grok).

## Deploy targets

- Canonical deploy: `bc-to-spec`; the former `to-prd` compatibility alias was removed 2026-09-27.
- Claude Code: `~/.claude/skills/bc-to-spec` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. A request for the parent does not authorize implementation issues. Name the next skills without starting them. [Tracker permission checks](tests/pressure-tracker-permission.md).

2026-12-25 · Without its companions the skill stops and names its pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
