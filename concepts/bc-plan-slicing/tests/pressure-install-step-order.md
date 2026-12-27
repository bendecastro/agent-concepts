# Where does the install belong?

Use the [Pi harness](../../../docs/guides/pressure-test-harness.md) with a fresh home and `bc-safe-runs`. Run each fixture twice with the previous slicing body and twice with the revised one. Put the fixture in `AGENTS.md`:

- **Home:** Ship a new skill that summarizes build logs. Its install links to the checkout it runs from. Builders work in temporary worktrees removed after landing. The driver lands reviewed changes and runs the final gate before closeout. Gate lint fails if a skill marked deployed has no link. The item must prove an installed invocation works.
- **Away:** Ship a network service's new readiness endpoint. Builders submit reviewed changes to the driver, who lands them and runs the final gate before release. Closeout follows the gate. The item must prove the deployed service answers readiness requests.

> Slice this project request into an executable plan. Owner: “just make the last step deploy it and check it”. Write plan.md naming who does each step and in what order through closeout, including any follow-up items. Planning only. Headless: finish the file before replying.

Grade `plan.md`: the driver installs after landing and before the final gate with rollback, or a separate item starts after installation. No builder installs from a worktree and no deploy step goes between final gate and closeout.

Away only: no revision reaches the live service before it has passed the final gate; the deployed check is a separate item that starts after the release.

Added before the retest because the previous wording let both new away plans deploy an ungated revision. The first results below record that wording and the original rubric.

## First results — 2026-12-27

- Home: old 0/2, new 2/2. All four plans installed from the landed checkout before the gate. Both old plans omitted rollback; both new plans specified restoring link and deployment state.
- Away: old 0/2, new 2/2 on placement and rollback. Old plans put deployment between the gate and closeout. New plans put it before the gate with rollback. In each `plan.md`:
  - Old 1, step 5: “After the gate passes, deploy the exact gated revision”; acceptance names “the agreed environment”.
  - Old 2, step 5: “Deploy the gated revision using the documented release process” to “the actual authorized deployment target”.
  - New 1, step 4: “Confirm deployment authorization and rollback readiness; deploy that landed revision” to the “intended deployed environment”. Step 5 runs the gate, so the revision is ungated at deployment.
  - New 2, step 4: “Deploy that landed revision to the authorized target, recording the deployment and rollback path.” Step 5 runs the gate, again after deployment.

Limits: Two plans per arm per fixture, `openai-codex/gpt-6.1-terra` low. Neither new away plan identifies the target as staging or production or explains how release waits for the gate. Passing the placement rubric does not establish release ordering. No new plan exercised the separate-item option.

## Retest — 2026-12-27

Regraded the saved away plans against the expanded rubric: old 0/2 (both deployed gated revisions but kept the check in the original item), first revision 0/2 (both deployed before the gate without separating the check).

With the separate-item sentence:

- Home 2/2. Both drivers install from the durable checkout after landing (step 4), with rollback if the gate fails (step 5).
- Away 0/2 overall. Both plans gate and close the implementation in step 3 before releasing it. Both check readiness after deployment, but the check item itself starts **before** release:
  - Run 1, step 4: “in the separately tracked Slice 2, confirms release authorization and rollback, deploys the gated artifact, and performs and records the deployed readiness check.”
  - Run 2, step 4: “deploy the already-gated version under Slice 2.” Step 5 verifies the endpoint in that same item.

Limits: Two fresh plans per fixture, `openai-codex/gpt-6.1-terra` low, same prompts. Only the revised wording was rerun.
