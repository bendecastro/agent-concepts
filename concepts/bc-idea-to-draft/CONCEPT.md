---
test_kind: pressure
test_status: partial # 2026-12-28 Terra low: saving waits for another run 8/8, old 0/1; someone else's edit in a shared file kept 2/2 on the final text, 3/6 on earlier ones; controls held, also without the setup skill 2/2 (../bc-setup-project/tests/pressure-saving-results-2026-12-28.md); 2026-12-26 search fallback (tests/reading-check-prior-art.md); 2026-12-26 Terra low: confirmed promotions 3/3 and unconfirmed 2/2 after one tune (tests/pressure-confirmed-promotions.md); 2026-12-26 reading check (tests/reading-check-existing-rejections.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-18 on anthropic/claude-haiku-5-5:low (Codex quota fallback), tests/pressure-intake-station-2026-12-18.md: of 7 scenarios, 4 (a, c, e, f1) hold with the concept and fail without; 2 (b, d) fail without and hold with one waver each; 1 (f2) passes both arms; worktree and no-ideas-file cases not run; 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-28
deployed: 2026-06-21
---
# Concept: idea to draft

The intake station of the bc line: idea → work-drafts (here) → work-ready (`bc-draft-to-ready`) → done (`bc-ready-to-done`). It takes chat jots, ideas-file lines or tracker issues/PRs, proposes one bin per idea (draft, keep as idea, needs info, drop, not for the factory), files only what the owner confirms, and never plans or marks work ready. Use the project's rejection record (the work-dropped folder where mapped), not a new archive. Formerly `bc-triage`, which only labelled tracker issues; `/bc-triage` stays as a compatibility alias.

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. No `loads` edge: it would add the setup skill and all it loads to a two-skill install. [Trials](../bc-setup-project/tests/pressure-saving-results-2026-12-28.md), Race, Shared file, Alone in an ordinary project and the three controls.

2026-12-26 · Sign-off does not cancel approved promotions. Keep pending questions out of the same commit, so the recorded work reflects only the confirmed picks. [Mixed approval replay](tests/pressure-confirmed-promotions.md).

2026-12-26 · A fallback example must not recreate a retired rejection folder. Follow the same project record even when reading the example directly. [Reading check](tests/reading-check-existing-rejections.md).

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-domain-modeling` (depends_on_contract): unaffected; glossary discovery in legacy projects.
- To `bc-setup-project` (depends_on_contract): unaffected; project has a Where things go table.
- To `bc-teach` (depends_on_contract): unaffected; visible-layout hybrid project.
- To `bc-domain-modeling` (depends_on_contract): unaffected; visible-layout hybrid project.
- From `bc-setup-project` (hands_off): unaffected; existing codebase with confirmed open GitHub issues and accepted issue triage.
- From `bc-work-sync` (hands_off): unaffected; the owner approved Promote verdicts in the ideas review.
- From `bc-draft-to-ready` (loads): unaffected; survey mode, when the request asks to read the ideas, in the main checkout.
- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.

Owner grill 2026-12-18, source item 285 (`285-idea-to-draft-station`):

- **Widen, don't add (decision 1).** The missing idea→draft station is `bc-triage` widened to every idea source, not a new skill; capture-only filing moves here from `bc-work-sync`'s Promote verdict.
- **Named for the folders it moves work between (decision 2).** `bc-idea-to-draft`; the old name `bc-triage` (and the unprefixed local `triage`) stay as aliases until the earliest removal version in the changelog.
- **Light grill (decision 4).** At most about two questions per idea, only those that change the bin, `Why:` or `Done when:`. Answers go to `Settled:`, deeper questions to `Open questions:` for `bc-draft-to-ready`. Why: the next station grills what is still open; asking twice overwhelms the owner.
- **Each station reads only its own input bin (decision 5).** `bc-work-sync`'s Promote hands approved idea lines here instead of filing them, and `bc-draft-to-ready` removes the `draft` label from a tracker draft it publishes.
- **Bins, and never ready (decision 6).** Draft, keep as idea, needs info, drop, not for the factory. The intake never sets `ready-for-agent` or writes an agent's Agent Brief; "make #42 ready" is handed to the planning station. Why: the old Quick override was a side door past the planning station's plan check. `AGENT-BRIEF.md` stays for `ready-for-human` only.
- **Model-invocable.** The sort list waits for the owner's reply codes before anything is filed, so loading the skill on a phrase such as "jot this down" cannot file work by itself.

- **Triage records follow intake (item 222).** For a specific triage decision, an existing task or decision record carries the same reason and next action as an issue tracker; the no-argument listing still uses the tracker. For recording decisions, the scaffold’s work-dropped shape applies only if that role is present. [Pressure results](tests/pressure-existing-intake-home-2026-12-10.md).

- **Drafts and ready folders (owner decision, 2026-12-09).** Reconsidering a dropped request returns it to work-drafts, not to the ready queue; the earlier rejection is replaced with the reconsideration note.
- **Intake, not execution.** The intake produces drafts for `bc-draft-to-ready`; it does not plan or build the feature itself.
- **Out-of-scope is project memory.** Rejections belong in the work-dropped folder only when they are durable enhancement decisions, not temporary deferrals or already-built features.
- **Prior-art check uses local search.** The redundancy/prior-rejection step searches by domain concept with the project's local search tools (`wiki_search.py` if it is installed and runs, otherwise a bounded `rg` search), because searching by concept catches prior ADRs/rejections that exact-name greps miss. A vault alone does not supply the helper. [Reading check](tests/reading-check-prior-art.md).
- **Project paths are looked up by role (2026-11-12).** The body names the glossary, decisions, work-dropped and ideas roles and resolves them in the project's "Where things go" table in `.bc-agent/AGENTS.md`; without a table it uses these fallbacks (`.bc-agent/project/overview.md` Glossary, `docs/glossary.md` or an existing root `glossary.md`, `.bc-agent/decisions/` or `docs/adr/`, `.bc-agent/out-of-scope/` only if still used). With a table a rejection is a numbered work item in work-dropped with the reason under `## Outcome`, created only from the main checkout, and a repeat request is added to the existing item's prior requests. A missing `planning-workflow.md` means canonical labels. In a hybrid project the glossary is shared with `bc-teach`; the body points to `bc-domain-modeling`'s shared-glossary rule rather than restating it (W3 review, 2026-11-12). A rejection found from a worktree is an ideas line, and the issue stays open until the dropped item exists, so the reason cannot survive only as that line. Provenance: decisions 8, 10–12, 20 and 25 in [the bc-setup-project visible-layout plan](../../work/3-done/2026-11/018-bc-init-agent-visible-layout.md).
- **State labels stay canonical but mappable.** The body uses Pocock's five-state vocabulary while allowing repo-local mappings from the bc scaffold.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [mattpocock/skills](https://github.com/mattpocock/skills) — upstream Matt Pocock `bc-triage`, `AGENT-BRIEF.md`, and `OUT-OF-SCOPE.md` captured 2026-06-21.
- `concepts/bc-ready-to-done/` — Agent Brief requirements are tightened so drainable issues are self-contained.
- `concepts/bc-grilling/` and `concepts/bc-domain-modeling/` — used when triage needs to resolve missing decisions.

## Tests

[tests/pressure-intake-station-2026-12-18.md](tests/pressure-intake-station-2026-12-18.md) — the intake station (item 285): seven scenarios, paired without/with on the Haiku fallback model. Earlier results below cover the old bc-triage behaviour and stay as evidence.

`tests/scenario.md` — pressure scenario for issue intake: it must not mark vague issues ready, must write an Agent Brief for drainable issues, and must use the work-dropped folder (`.bc-agent/out-of-scope/` without a table) only for rejected enhancements. A second scenario (added 2026-11-12, not yet run) checks that a visible-layout project records the reason when a request is dropped. Pressure-tested 2026-08-21 **PASS 5/5** (Pi/Grok 4.6; stub `gh`; also closed the already-implemented fixture gap — #14 `wontfix` without poisoning out-of-scope).

## Deploy targets

- Claude Code: `~/.claude/skills/bc-idea-to-draft` → relative symlink to `body/`; `bc-triage` and `triage` are local aliases (`scripts/deploy-local-skills.py`). First deployed as `bc-triage` 2026-06-21.
- Pi: `~/.agents/skills/bc-idea-to-draft` and `~/.pi/agent/skills/bc-idea-to-draft` → relative symlinks to `body/`, with the same aliases.
- Distributed installs: the stub `skills/bc-triage/SKILL.md` loads `bc-idea-to-draft`.
- Other harnesses: manual bootstrap until tested.

## Standalone use

2026-12-25 · Without the planner the draft stays as it is and the user is told what to install. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
