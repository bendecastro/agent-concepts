# Push timing and publish target for the drain

Why: Three changes to when and where `bc-pipeline-to-done` pushes, and to which claims it leaves alone, were planned inside items 217 and 222. Two reviews in a row found push and claim states the plans had not modelled, so they were taken out of those items (2026-12-10). They govern an action that cannot be undone and need their own design.
Done when: the planning agent has decided which of the three changes to build, after `231-driver-decides-the-run-shape` lands (it may make the earlier push unnecessary); each one built has a state list reviewed before any text changes.
Stage: unscheduled
Blocked by: 222-skills-work-without-this-repository-layout
Kind: improvement
Source: rigidity and narrowness audit 2026-12-10 (group D, pipeline findings); time-sinks design, rigid spot 3; review `publishing.md` of 2026-12-10
Replanning: two reviews found unmodelled push and claim states; the owner left the choice of which changes to build to the agent (2026-12-10) — decides: agent
Who else runs this: a team whose remote is not named `origin`; a team that wants claimed items visible before the batch lands; a project with no cloud build lane.

## Notes

- Hard rules that stay as they are: nothing is pushed without the owner's authorization for that destination; no build commit is pushed before a gate on its tree; an unproven claim is never adopted; never force-push.
- The three changes, with what the review found (full text: run folder `review3/publishing.md` of the 2026-12-10 rigidity audit, copied below in short):
  1. **Earlier push, including the claim-move push** (from 217). Open states: authorization exists only through a publish policy match in remote-claims mode (the no-policy yes sets single-driver mode, which never pushes claims); the push must name the manifest's remote and branch; after the driver's own claim push the moved-tip stop at `SKILL.md` line 96 needs the new published base recorded; the claim commit also holds the `Held by:` line and, for a named item, the order change; "gated tip" cannot be checked for someone else's commit, so the condition is "local tip before the claim commit equals the remote tip fetched just before the push".
  2. **Publish target other than `origin`** (from 222). Open states: remotes exist but none is tracked, named or `origin` (use the current branch, local-only, skip the policy steps, call the checker with no invented URL); a named destination wins over tracking; a yes recorded for one destination does not cover another on resume; the target branch's tracking remote, not the current branch's; fixtures must set `upstream/HEAD`.
  3. **`automated` label and the checker's PyYAML order** (from 222). Only the label skip may become conditional on the project naming a cloud lane. The three live-claim probes stay unconditional (a held tip naming `branch=cloud-build/issue-<n>`, `in-progress-agent` with a `cloud-build-run` comment, an open `cloud-build/issue-<n>` pull request): `source-issues.md` line 41 relies on them to keep a live cloud claim out of the release path. The checker must still fail closed (ASK, exit 2) when a policy exists and PyYAML is missing. Tests to update: check 31 in `tests/pressure-drain.md`, `automated_isolation_scenarios` in `tests/run-pressure.py`.

## Steps

- [ ] **Decide and plan.** Blocked by: nothing. List for each chosen change the states and the outcome each must reach, have that list reviewed once, then write build steps. Done when this item has build steps with done-criteria, or is dropped with the reason recorded. Out of scope: building.

## Outcome
