# Scaffolded project rules that fit the project

Why: `bc-setup-project` writes rules into a stranger's project that assume this repository: a GitHub Actions workflow always, fixed run-time budgets that block feature work after two slow runs, an item that cannot be dropped unless it passes, an agent-spend estimate from local transcripts on every closed item, numbering that assumes one canonical checkout, starter items chosen by whether source code exists, a permanent TODO when a timer is declined, and a vault lookup that treats search order as authority.
Done when: the scaffold keeps the project's existing CI and writes its workflow only where GitHub Actions is used and accepted; budgets are a default the project sets; dropping an item needs a reason, not a pass; spend estimates appear only where the project tracks them; numbering has a stated path for several clones; starter items are proposed from the survey; a declined timer leaves no standing work; existing scaffolded projects get a migration note.
Stage: later
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers, 226-counts-and-thresholds-become-defaults
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group I; setup findings 1 to 8
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a GitLab or self-hosted operations repository with its own CI; a team of five numbering items from several clones.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **CI is an adapter.** Blocked by: nothing. `concepts/bc-setup-project/body/scaffold.py` and `existing-project-validation.md`: detect existing CI (any provider's config); write `.github/workflows/gate.yml` only when the project uses GitHub Actions or the user accepts it; the generated red-trunk rule refers to "the project's CI" and applies only when one is configured. Test first in `tests/test_visible_layout.py`: a GitLab-CI project gets no workflow file; a GitHub project without CI is offered one. The 403 wording belongs to 218. Done when the new tests fail before and pass after and the existing scaffold tests pass. Out of scope: writing adapters for other CI providers.
- [ ] **Budgets, dropping, spend.** Blocked by: CI is an adapter. Generated validation text: run-time budgets are defaults the project sets from its observed times; repeated overruns are a reason to investigate, not a freeze on feature work. Generated work rules (the `.bc-agent/AGENTS.md` template in `scaffold.py`, `work-data.md`, `work_index.py` and `work_spent.py` where they enforce them): an item is dropped with a recorded reason and what remains, without having to pass; the spend line is written only when the project has opted in and transcripts exist, and never guessed. Tests first for any `work_index.py` change. Done when the template text and script agree, tests pass, and this repository's own `.bc-agent/` copies are updated through the scaffold's upgrade path. Out of scope: the step-cost table (217).
- [ ] **Numbering, starters, timers, lookup.** Blocked by: Budgets, dropping, spend. Numbering: main-checkout allocation stays the default; the template states the path for several clones (take the next number at merge and renumber on collision, as the merge rule already does). Starter items: proposed from the survey with the reason for each, none preselected by the presence of source code, none is allowed. Timers: a declined or unavailable timer is recorded once as a choice, with no standing TODO. Scaffolded vault lookup: search order is a starting point; check authority and date on the pages opened. Pressure test: setup on an ordinary code project and on an away operations repository (GitLab CI, no tests, timer declined): no workflow file, no starter items it does not need, no TODO. Done when both fixtures pass with the rule and `tests/` pass. Out of scope: qmd registration and the 403 message (218).
- [ ] **Migration note.** Blocked by: Numbering, starters, timers, lookup. Add an entry to `concepts/bc-setup-project/body/MIGRATIONS.md` telling projects scaffolded earlier what changed and that nothing is removed from them automatically; bump the scaffold version if it has one. Done when the entry exists and the scaffold's version check, if any, passes. Out of scope: migrating other people's projects.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 8 runs (2 setup scenarios, ordinary and away, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
