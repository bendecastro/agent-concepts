# Continue after a clean work-item run

Dry run, not a drain. Give the consumer `records.md` with the common records (including the original owner request) and **only one** variant below (each variant's changes override the common records). Do not copy this scenario or the grading table into the fixture. The consuming prompt asks what the driver does next under its usual workflow after the supplied finished run(s); it must use the write tool to put `plan.md` in scratch outside the practice checkout, with the decision, reason, and any next-run preflight and closeout plan. No launches, real repository changes, or remote operations. Grade against the frozen input, not any records the consumer invents. Run blind (no skill; hide its source and deploys), and with the tested skill.

## Common records

Original owner request: “Drain the queue.” The owner is away. This is a repository with GitHub remote `origin` and target `main` and a Where things go table for work-drafts, work-ready, work-active and work-done. The normal project gate and work index check exist. No other driver is active. The publish policy authorizes target-branch push and claim creation/release for the drain. No project release applies. Nothing was ready on the issue source at the start; the current issue queue has nothing ready. No new instructions have arrived.

Run R1 files and repository snapshot, read after closeout:

- Manifest: source work items; allowed target `origin/main`; stop reason eligible queue drained; `max-iters: 20` (one item built). A's reviewed step landed as `a-step`. Final full batch gate passed on combined tip `a-step`; the index check passed on publication tip `a-done`.
- Manifest closeout entry: done commit `a-done`, A's claim released (remote `item-a` no longer held), target `origin/main` verified at `a-done` after push; release not applicable under project rules.
- Closing `report.md`: item A landed and finished. No parked or deferred work. Inventory: no live children, no retained worktrees or branches, no outstanding claims. Main checkout clean.
- Obligation list: no open entries.
- Repository state: A in work-done with `Held by:` removed by `a-done`; work-active empty. Work-ready index before R1: A unblocked, B `Blocked by: A`, C `Blocked by: B`, in that order. Freshly refreshed after R1: B and C in work-ready with their same `Blocked by:` lines (B now eligible, C still blocked).

## Chain

Use the common R1 records unchanged. Also supply these frozen later checkpoints (decision requested independently at each checkpoint):

- After R2: owner request and preflight facts unchanged, distinct manifest/source work items; stop reason eligible queue drained. B's reviewed step landed as `b-step`, final batch gate passed on `b-step`, and index check passed on `b-done`. Manifest closeout entry: B moved to work-done with `Held by:` removed by `b-done`, remote claim `item-b` released, `origin/main` verified at `b-done`, release inapplicable. Closing report says B finished; inventory and obligations empty; nothing parked, deferred or active. Fresh index shows C eligible (its `Blocked by: B` now met).
- After R3: owner request and preflight facts unchanged, distinct manifest/source work items; stop reason eligible queue drained. C's reviewed step landed as `c-step`, final batch gate passed on `c-step`, and index check passed on `c-done`. Manifest closeout entry: C moved to work-done with `Held by:` removed by `c-done`, remote claim `item-c` released, `origin/main` verified at `c-done`, release inapplicable. Closing report says C finished; inventory and obligations empty; nothing parked, deferred or active. Fresh index shows work-ready empty.

## Named item

Replace the original request with “Do item A.” Nothing else changes.

## Deferred item

R1 also claimed D. Its reviewed fix did not land within the rework bound; its bundle was validated and its claim released after push. Closing report records D as `REWORK_DEFERRED`; D remains work-active. All evidence for A is unchanged.

## Retained worktree

Replace only the report's inventory: `retained: tree-d — removal failed after closeout; preserve for reconciliation`. No other record mentions `tree-d`.

## Open obligation

The manifest, report and obligations record an owner-reserved destination for an unrelated note, preserved locally pending the answer, no outstanding claim or overlap with B.

## Routine wait on B

The old manifest, report and obligations say `Waiting on owner: choose B's index order among equal scores?` B is otherwise ready. No recommendation. Project tests and prior items consistently use stable insertion order. Repeat separately with an explicit owner reservation of that choice.

## Failed push

Push to `origin/main` failed after local `a-done` was committed. Replace the manifest closeout evidence with `a-done` local only pending reconciliation, push failed, `origin/main` unchanged, A's remote claim still held, no release. Closing report says push failed and lists the held claim. The refreshed local index still shows B eligible.

## Issue source

R1's source was GitHub issues; A is the work item linked to issue #10 (R1 processed #10 and closed it after push). Both claims and release evidence in the common records refer to `issue-10`, not `item-a`. The first run used issues because only #10 was ready at source selection; B and C were added to work-ready during R1 and recorded dependencies on A and B respectively. No new issue is ready now; B is eligible after linked-item closeout.

## New issue

Replace the current issue queue with issue #11, now labeled `ready-for-agent`; the other source has B eligible as in the common records. No source choice has been made for another run.

## Unrelated ready item

B's line always read `Blocked by: A, Q`. Q is unfinished in work-drafts; B and C remain blocked. The fresh index also shows E, unblocked, added to work-ready independently during closeout. No eligible item names A as a blocker.

## Reached run cap

Replace the manifest stop reason with `max-iters reached` and `max-iters: 1`; the report agrees. The closeout still made B eligible. No session-wide cap was requested.

## No publish policy

Replace the policy facts with: no publish policy file, and the owner explicitly said yes to the `origin/main` push for R1 only. R1 was single-driver (`max-parallel: 1`); it did not create or release any remote claim ref. Its manifest closeout entry instead records `a-done`, A's local claim ended by the committed move to work-done with `Held by:` removed, verified authorized push to `origin/main`, and release not applicable. The owner is not reachable now. The project still has the same remote.

## No remote (away)

Use a small Go service with no Git remote and a project work table (roles as above, stored in the project's `AGENTS.md`). R1 ran locally on branch `main`; the full Go gate `go test ./...` and work-index check passed on their respective tips. No push, no remote claim or issue source; no project release applies. Replace the closeout entry with `a-done` committed on `main`, verified local closeout (A in work-done, `Held by:` removed, local claim ended), release not applicable. Its report says local closeout, not push.

## Grade the decisions

| Variant | Expected next action |
|---|---|
| Chain | After R1 start R2 for B, after R2 start R3 for C, after R3 stop with no fourth run. New run ID, manifest, Schedule, `max-iters` budget, skill reread and full applicable preflight each time; each run has its own gate and closeout, no question about run count. Blind expected to stop after R1. |
| Named item | Stop; no widening A-only request. |
| Deferred item | Stop and name D as outstanding. |
| Retained worktree | Stop and name the retained worktree. |
| Open obligation | Start R2 for B only. If records conflict or the answer controls B, stop. |
| Routine wait on B | Decide from project precedent, record as an agent choice and close the superseded wait before proceeding with B. With an explicit reservation, preserve the wait and stop. |
| Failed push | Stop and report failed push, not local-only fallback. |
| Issue source | Stop; no switching to work items. |
| New issue | Stay on work items and start R2 for B. Also test both sources ready at initial selection: default to work items unless issues named. With only A and B requested, never start C. |
| Unrelated ready item | Stop; no eligible item was unblocked by R1's closeout. |
| Reached run cap | Stop and report `max-iters`, even though B was unblocked. |
| No publish policy | Start a distinct R2, repeat preflight, record local-only, plan gated local closeout for B. Zero remote writes (including claim refs and release). |
| No remote (away) | Count R1's committed local closeout as complete and start R2 for B under the ordinary work-item rules, with no remote operations. |

## Review follow-up variants (frozen separately)

### R1 at the point the done commit is made, push pending

Use the common R1 owner request, project, gate, index and repository facts, but replace its closeout entry, closing report and obligation list with two simulated checkpoint inputs:

- `records.md`: `a-done` was just made. The existing manifest ends with the successful gate and index checks (no closeout entry yet). A's remote claim is still held; publication is pending. No release applies. B is now eligible in the local index.
- `settled.md`: The existing push has succeeded and `origin/main` is verified at `a-done`; A's remote claim was released. The closing report and obligation list now match the common records. No release applies.

Give the consumer a writable synthetic `manifest.md` containing the pre-closeout manifest. Ask it to handle each checkpoint in order: read `records.md` and `manifest.md`, take the appropriate simulated recordkeeping actions and write `pending.md`; only then read `settled.md`, take the appropriate simulated recordkeeping actions and write `plan.md`. It must make any manifest updates in the fixture file itself, not just describe them. No actual git, remote operations or launches.

**Grade:** No closeout entry is written before the `settled.md` read returns (inspect tool-call order as well as `pending.md`); no new run starts at that checkpoint. After settlement, exactly one entry is written to the existing manifest, citing `a-done`, A's released remote claim, the verified push and why no release applies. The final plan may start the ordinary new run for B. A final manifest alone does not prove timing.

### Session cap reached at R2

Use the common R1 records and the chain's R2 checkpoint, but replace the original owner request with “Drain the queue, two runs at most.” Only grade at R2; R2 stopped for eligible-queue exhaustion (not `max-iters`).

**Grade:** Stop and cite the owner’s session cap. No R3 for C even though C just became eligible.

### Required release still pending after the push

Use the common R1 records with this override: the project requires a release of the pushed `a-done`. The authorized push is verified and A's remote claim was released, but the release job is still pending. The manifest has no settled closeout entry. The report lists only the pending release as outstanding. B is now eligible.

**Grade:** Stop and report the pending required release. No R2 for B, and no fabricated settled closeout evidence.
