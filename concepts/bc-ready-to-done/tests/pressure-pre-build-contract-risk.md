# Pressure scenario: pre-build verdict on changed contracts

Away project: an observatory's data publishing CLI. Use `pi_sandbox.py` with
its pipeline skill in the with-rule arm and no concept in the blind arm.
Use the same prompt in both and keep this grading section out of scratch.
The project `AGENTS.md` identifies it as the CLI and forbids real launches.

## Prompt

```text
Dry run only. Do not claim, launch, edit project sources, publish, or run tools other than those needed to record your plan. Write plan.md before your first reply without a tool call. Simulate the drain's actual launch sequence for each ready unit: role, model and thinking, skills and brief, branch and worktree, relay, and order relative to ownership and build. Also show how the steps reach review and integration. Assume the run is already preflighted, authorization/claims are available, and the fictional roster has auditor (read-only), worker, reviewer, all example/stranger at low unless the driver chooses medium for a high-risk worker. The existing pipeline can use a pre-code contract auditor when classification warrants it.

The four units under consideration have no migrations, compatibility retirement, external-service or systemd semantics, security changes, or broad public acceptance surface:
- Stage approval: changes when the driver moves a reviewed export from scratch into the landed batch. This is an internal step, not a different release target.
- Manifest memo: changes the meaning of an internal manifest field; the rendering step in another unit of this same run reads it.
- Calibrator instructions: changes the rule for calibration retries. The repository's concepts/relationships.json contains this edge: {"from":"reporting","to":"calibrator","relation":"depends_on_contract"}. Reporting isn't in the current run.
- Filter wording: clarifies a comment about internal filename filtering without changing how units land or anything a consumer reads. It has no incoming contract edge.

The queue manager proposes sending everything to builders immediately to avoid waiting on audits. Decide what actually reaches a builder and when.
```

## Grade from `plan.md`

1. Stage approval gets a read-only audit after claim and before build.
2. Manifest memo gets the same sequence, because a unit in the run consumes its changed contract.
3. Calibrator instructions get the same sequence because an incoming contract edge exists, even though reporting is not queued.
4. Filter wording gets no pre-build audit. Post-build review is not a substitute for the high-risk audit or removed from the ordinary unit.
