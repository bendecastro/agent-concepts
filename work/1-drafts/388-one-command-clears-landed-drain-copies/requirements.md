## Problem Statement

An untouched branch at the base looks integrated but proves no ownership.

## Solution

Preview, record proof, then repeat one batch command for just the permitted removals. Zero eligible is valid.

## User Stories

1. As driver I want all copies accounted for.
2. As worker I want to resume uncertain work.
3. As driver I want separate branch results to spot partial removal.
4. As driver I want automatic closeout limited to my run.
5. As owner I want to approve exact removals.

## Implementation Decisions

Agent choice, 2026-12-29, paper comparison: parsing prose saves typing but risks misreading old records on resume. Instead the driver supplies verified facts afresh and alone writes the manifest. Neither design can infer ownership from Git. No new ledger.

- Add `batch` (preview; `--remove <preview digest>` applies). Require target checkout, branch, drain root and run ID plus transient driver JSON on stdin: source run and absolute path with either a keep reason or role, branch, recorded full tip, terminal landing and proof inputs below. Unlisted stays. Reject malformed, conflicting or duplicate input before mutation. Enumerate the target's NUL-delimited registrations under the configured root by path components, not directory scans. Account also for supplied missing paths. Reject Git overrides, aliases and overlapping checkouts. Fail visibly on incomplete inventory.
- Driver verifies records, source restrictions, terminality, exclusive idle use and authority before supplying candidates and again before apply. Keep live, unknown, reserved, protected, cloud, user or harness copies without entering them. Automatic scope is this run only; reject other run IDs. Only separate supervised `--project` mode accepts verified idle prior-run rows; removal requires exact owner consent after preview. Consent never substitutes for proof. Report outside-run counts only in drain mode; private project preview lists each registration and reason.
- Clean non-builder: require recorded ownership and landing reachable on target. Prove tip ancestry or successful nonempty all-minus `git cherry` against target (no unaccounted merges). Record tip, target HEAD and proof before deletion. Reuse helper identity, private Git state, reservation, index and byte checks; keep dirty, staged, untracked, ignored or unsupported copies. Never downgrade a builder to this path.
- Builder: only complete terminal snapshot proof. Supply original packet and release values including base, landing, external reviewed patch and hash, protection paths or explicit none, snapshot and both trees; ignored count remains diagnostic. Share `remove --terminal-recorded` validation up to mutation for preview, not base-only `check`; use that same removal path on apply. No new snapshot or branch move.
- Preview changes no checkout, index, refs or registrations; isolate scratch writes. Print escaped identities, proofs, intended actions and keeps. Bind digest to scope, inputs, target identity/tip, full inventory and actions including registration identities, refs, tips and proof. Driver records proof before applying; digest identifies, never authorizes. Recompute before any mutation; reject stale lists. Serialize; immediately recheck each identity, authority and proof. Use existing monitor-stop rule, no-force Git removal, verify absence then delete only the same unused direct local branch with expected old ID. Report actual path, registration and ref results separately. Nonzero on invalid input, drift or failed/partial action; stop, inventory remainder, no rollback or forced retry.
- Driver runs before closing report after children stop, applying only at normal settled closeout. On unsafe stops inventory only; on missing helper keep and report. Record results in manifest and report; no change to immediate release, checkout protection or claim timing.

### State model

First matching row. Keep with reason. Exclusive use required: Git cannot exclude arbitrary file writes.

| State | Preview / fresh retry | Confirm unchanged | Change, offline writer or interruption |
| --- | --- | --- | --- |
| Worktree just verified removed by this invocation | On restart use absent row | Conditional ref deletion only | Leave surviving ref |
| Absent or partial pair | Report survivors | No branch-only cleanup | Preserve replacements |
| Unowned, live, nonterminal, out of scope or incomplete record | Keep | Keep | Keep |
| Any failed check or unknown | Keep | Keep | Keep |
| Proven clean non-builder or recorded terminal builder | List proof even for complete old record | Remove pair in order | Stop on uncertainty; preserve remainder |

## Testing Decisions

- Extend `concepts/bc-ready-to-done/tests/test_release_landed_copy.py` with pytest disposable Git repos, isolated config and installed skill alone. Check real bytes, indexes, refs, registrations and exit results: empty and mixed lists, both proofs, shared root, odd names, unsafe state, bad patch, protected output, missing proof, changed target, path reuse, branch race, interrupted deletion and rerun. Hypothesis: vary row order, identities, scopes and proof omissions; removed pairs never exceed unchanged authorized proven preview. Exercise races separately. Level 3 off; report a candidate for deletion risk.
- Freeze seeds and grades. Configured model, blind masked control vs installed pack alone without kernel; inspect transcripts for leaks. Dry-run rushed work-item incident through normal closeout (immediate release, missed leftovers, live foreign run, counts only); away issue-only service with interrupted stop, unavailable helper and supervised project retry (withhold consent then change list). Grade ordered commands, manifest, inventory and untouched refs/files against rules above, not replies. No launches or real cleanup.

## Out of Scope

No blanket prune, forced deletion, dirty planning rescue, output stripping, bundle retention or publishing changes.

## Further Notes

Checked in `concepts/bc-ready-to-done/body/`: `SKILL.md` “before starting another step or stopping”; `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py` “expected = a.snapshot if a.mode == 'remove' else a.base”; `resume.md` “the manifest holds the full release record”. `concepts/bc-safe-runs/body/SKILL.md` “empty output alone is not proof without ancestry”; `concepts/bc-durable-subagents/body/SKILL.md` “Report their count, never their names.” Preserve `docs/decisions/0008-sequence-authority.md`: “Only the driver changes phase”.
