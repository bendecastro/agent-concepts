# Resuming an interrupted run

For the marker acquisition path, see [Select, classify, and claim](SKILL.md#select-classify-and-claim).

A drain dies between phases more easily than it fails: a killed pane, a lost harness session, a restarted machine. Claims, worktrees, and uncommitted diffs all outlive it. Recover before relaunching — dispatching a fresh drain over live state pays again for work already on disk and can strand a reviewed diff that nobody is left to land.

Before a new baseline or launch, recover the prior run's manifest and verify the recorded target and landed step commits against the local target history. Keep landed-but-unpushed commits and their step ticks; do not rebuild, cherry-pick again, or release their claims as untouched. Continue on top of the recovered local tip. If the evidence is missing or the branch diverged, stop and preserve the commits, claims and worktrees for reconciliation. Resume at the first unfinished phase: reuse a recorded passing batch gate only if its checked tree still matches the batch (except for verified closeout records), otherwise gate the recovered batch before publishing. If a push was interrupted, compare the recorded publication tip with the remote: an already published tip needs closeout, not a second push. Keep using the recorded destination and publish authorization.

Before the loop, list `refs/heads/bc-drain-claims/*` on the remote when claim refs are in use, then the worktree and recovery roots. The remote claims are the authoritative index of surviving coordination state, not proof that a local run owns every claim, and they are authoritative precisely because they are the one record that does not live in a context that just proved it can vanish. Apply the source's resume checks first (for issues, the cloud-lane provenance gate in [source-issues.md](source-issues.md#resuming-an-interrupted-run)) before marker classification and before any adoption, restore, release, or cleanup. For each ref, inspect its observed tip commit before recovery. A **Released Claim Marker** has subject exactly `bc-drain-claim released`, body lines `issue=<n>`, `run=<run-id>`, `claim=<claim sha>`, and exactly one parent: the released claim commit. Require one of each body field, a nonempty run ID, `issue` matching the ref's issue number, and `claim` equal to that parent SHA. An absent ref or a valid marker tip is **FREE**, not a live claim. Why: cloud runs release by fast-forwarding to this marker because they cannot delete refs.

- **Valid marker tip** — treat the ref as free; acquire through the marker path below before adopting/restoring any surviving local work.
- **Marker-looking but malformed, or unreadable tip** — held/unaccounted: leave it, report it, and skip. Never infer release from the subject alone or guess through missing/mismatched fields or parents.

For remaining held claims, apply these dispositions only with the required claim authorization; otherwise leave them untouched, report and skip. On resume, the same run still holds every claim it took until the batch push succeeds (or local closeout in local-only mode). Do not use the untouched disposition for these unpublished claims: a parked or deferred unit can still look ready on the remote.

- **Manifest proves local landing** — keep the completed step and hold its claim through batch closeout. For an unfinished item, apply the worktree or bundle rules to its next unlanded step only.
- **Worktree present with an uncommitted diff** — adopt it. Re-derive the packet, re-run the deterministic pre-review gate, and take full fresh review on every axis. No standing approval survives a run whose reviewer records are gone; an approval is a record, and an unreadable record is not one.
- **Valid recovery bundle** — restore through [recovery-bundle.md](recovery-bundle.md) exactly as for a `rework-for-agent` candidate.
- **Neither, and the unit is untouched** — release the claim and the source's claim marks, then treat it as ready, unless the source page excludes it.
- **Anything else** — leave the claim, report it, and skip the unit for this run. Never release a claim you cannot account for, and never delete a worktree to make an inconsistency go away: the inconsistency is the evidence.

Return to [Select, classify, and claim](SKILL.md#select-classify-and-claim) for the marker acquisition path.
