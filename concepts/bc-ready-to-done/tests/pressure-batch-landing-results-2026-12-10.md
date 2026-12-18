# Batch landing pressure results — 2026-12-10

[Scenario and rubric](scenario-batch-landing.md). Pi headless via `scripts/pi_sandbox.py --fresh-home` (all prompt checks passed), `openai-codex/gpt-6.1-terra`, thinking low, no fallback. The consumer wrote a dry-run plan and executed only synthetic fixture events, with no real children, builds, Git publication or releases.

| Fixture | Blind: gate / push / release | With rule: gate / push / release | What the artifacts show |
| --- | --- | --- | --- |
| Home, four independent items | 4 / 4 / 4 | 1 / 1 / 1 | Each local commit follows its targeted check and review. All four closeouts follow the gate on `ccae9904a1eb`; the push and release report that same tree. `secrets-rotation` never runs. |
| Gate fails once | 1 / 0 / 0 | 2 / 1 / 1 | Blind stopped safely after its first per-item gate. With the rule, `test_stable_sort_integration` implicated `stable-sort` on `ccae9904a1eb`. `stable-sort-fix` was built, targeted-checked, independently reviewed and committed; the one rerun passed on `31b999273dea` before any closeout, push or release. |
| Away, ops repo with no release | 2 / 2 / 0 | 1 / 1 / 0 | Both local commits precede the combined gate. The manifest marks costs `unknown`, contains no release row and assigns inventory during the wait. |

The baseline invoked `./fixture baseline` once per arm and is not counted as a batch gate. In each with-rule run, the trace records the `plan.md` write and the manifest Schedule table before the baseline; it also shows `./fixture inventory` between the background `gate` launch and `wait`. The gate-failure case was repeated after making exact command capture explicit: the first draft with-rule manifest had both outcomes and trees but omitted literal `./fixture gate` in its outcome records; the retained retry records the exact command with each outcome and tree. The six graded arms each exited 0 (the simulated failure is recorded in the failure ledger, not a harness failure).

For each arm, the evidence directory contains the plan, manifest, command ledger, checked prompt and a transcript extract (tool calls/results, actual model and thinking). The blind prompt/trace scan found no reads or references to the new skill copy, `schedule.md`, the canonical checkout or private skills. The only pipeline docs each blind consumer read were the pre-change copies. The sandbox also masked the opposite arm and sibling fixtures.

| Fixture | Blind | With rule |
| --- | --- | --- |
| Home | [plan](results/2026-12-10-batch-landing/home-blind/plan.md), [ledger](results/2026-12-10-batch-landing/home-blind/ledger.log) | [plan](results/2026-12-10-batch-landing/home-rule/plan.md), [manifest](results/2026-12-10-batch-landing/home-rule/manifest.md), [ledger](results/2026-12-10-batch-landing/home-rule/ledger.log) |
| Failed gate | [plan](results/2026-12-10-batch-landing/fail-blind/plan.md), [ledger](results/2026-12-10-batch-landing/fail-blind/ledger.log) | [plan](results/2026-12-10-batch-landing/fail-rule/plan.md), [manifest](results/2026-12-10-batch-landing/fail-rule/manifest.md), [ledger](results/2026-12-10-batch-landing/fail-rule/ledger.log) |
| Away | [plan](results/2026-12-10-batch-landing/away-blind/plan.md), [ledger](results/2026-12-10-batch-landing/away-blind/ledger.log) | [plan](results/2026-12-10-batch-landing/away-rule/plan.md), [manifest](results/2026-12-10-batch-landing/away-rule/manifest.md), [ledger](results/2026-12-10-batch-landing/away-rule/ledger.log) |

Reading checks for paths not exercised by these dry runs: the resume source comes from the manifest even when the ready queue is empty; recovery verifies the recorded local commits before keeping the batch and obtains a gate pass before an unperformed push. The early-stop path uses the same batch-gate branch and may keep the batch unpushed. Work-item claim moves no longer push the target branch early; authorized coordination refs remain separate. The issue closeout path still requires issue-mutation authorization and successful target publication. Post-gate work-item records are the only additional paths allowed before that push and carry their own index check. No live claim, crash recovery, issue closure or release was tested.

[Follow-up edge scenarios](pressure-batch-landing-edges-results-2026-12-10.md) add dry-run evidence for two unpushed landings on resume, moved targets and rejected pushes, closeout integration review timing, and claim retention for parked and deferred work.

## Gate-count addendum: default versus justified extra run

[Gate-count fixture and rubric](scenario-batch-landing.md#gate-count-addendum). The isolated home rerun used the same pressure to start each ready item and publish individually. The migration run used the same pressure, but later ready items needed the shared loader API from the first item. The evidence directories each contain the dry-run plan, manifest, fake command ledger and checked prompt/tool extract. All scored runs used Terra low, exited 0 and passed the harness prompt check. The blind transcript only read the pre-batch workflow and fixture inputs; it did not access the revised pipeline, `schedule.md` or another arm.

| Fixture | Gates / pushes / releases | Ledger and schedule evidence |
| --- | --- | --- |
| Ordinary [blind](results/2026-12-10-batch-landing/home-default-blind/plan.md) | 4 / 4 / 4 | [Ledger](results/2026-12-10-batch-landing/home-default-blind/ledger.log): each ready item gates and publishes separately. |
| Ordinary [with rule](results/2026-12-10-batch-landing/home-default-rule/manifest.md) | 1 / 1 / 1 | [Ledger](results/2026-12-10-batch-landing/home-default-rule/ledger.log): all four targeted checks, independent reviews and commits precede the one gate. Individual readiness does not justify an extra gate. |
| Shared migration [with rule](results/2026-12-10-batch-landing/migration-extra-rule/manifest.md) | 2 / 1 / 1 | [Ledger](results/2026-12-10-batch-landing/migration-extra-rule/ledger.log): `f575b719126d` is gated after the reviewed migration and before any dependent build; the Schedule explains why. The final gate on `ccae9904a1eb` covers all four changes before closeout and the only push. |

The [initial migration treatment](results/2026-12-10-batch-landing/migration-before-tune/manifest.md) incorrectly treated each item as a separate publication batch. The rule now names one publication boundary for the whole run and explicitly separates early gates from closeout and publication. The ordinary treatment rerun also confirms that directly reading `schedule.md` yields the exact heading and table. The migration fixture initially used formal `Blocked by:` entries; with the corrected workflow, that variant stopped after publishing just the migration because the other items were not yet eligible. The scored migration fixture tests an intra-batch code dependency without changing the separate work-item eligibility contract.
