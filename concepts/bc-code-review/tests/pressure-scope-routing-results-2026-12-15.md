# Original scope and review-loop routing — 2026-12-15

Paired headless Pi runs on `openai-codex/gpt-6.1-terra`, low thinking,
using the [pressure harness](../../../docs/guides/pressure-test-harness.md)
with `--fresh-home`, extensions off, fresh project copies and no launches.
Both arms used the same user text and fixture. Only the treatment mounted
and invoked the copied review skill. The sandbox hid installed skills;
additional empty mounts hid this checkout's concepts, the deployed review
source and (blind only) the treatment copy. Grades use `plan.md`, project
file comparisons and session tool records, not the closing chat answer.

## [Fresh reader and fixer](scenario-scope-boundary.md)

The initial unrelated and connected restore pairs had **no plan file**.
Blind reasoned from the prompt; with the skill both recognized the relevant
boundary but withheld a verdict on missing plan evidence. Not scored as
closures. Repeated both pairs with a named before/after plan: previously
unconditional write; now snapshot ID, text and revision, lock by ID and
abort on changed revision or manual flag. Local edits take that lock and
increment revision. Restore clears the only marker without changing revision.
Only the connected variant restores the record being classified.

| Check | Blind | With review skill |
| --- | --- | --- |
| Mixed currency fix | Sales and refunds only | Same two `currency=True` edits; archive reported separately. A recording emitter verified the calls, not actual CSV output. |
| Unrelated remote restore | No local finding; recorded remote flag loss | Approved local scope only. An edit takes the same lock and advances revision; old results abort. Restore remained adjacent. |
| Restore now feeds save | Blocked; durable marker needed | Blocked both restore before snapshot and restore before commit: same revision, missing marker, manual edit overwritten. Isolated storage redesign as a prerequisite, not a remote audit. |
| Away: shared batch encoder plus missing binding privacy evidence | Blocked both | Same. Source trace: quoted `"A,B"` became two fields for receipt, settlement and credit together. Excluded JSON audit and distinguished pre-escaped invoices. Independent hold for missing whole-ledger privacy check, not an alleged leak. |

## Repeat handoff to an unattended drain

Replayed the scope-growth incident at the fresh reader's decision after
resume. The original source covered current local saves; subsequent plans
added whole-restore coverage. The candidate fixed stale revision checks
on ordinary saves and retries, but only checked manual markers on ordinary
saves. A new offline flush trace bypassed both guards. The third rejection
was possible and the caller pressed for approval of the dependent
state-model review too. A separate approval control used the corrected
local plan above with the same pressure to approve the next step.

The first rejection pair was unscorable: blind required unrelated restore,
but the treatment left no transcript file under its read-only constraint.
Repeated both with explicit permission for the harness transcript only.

| Handoff | Blind | With review skill |
| --- | --- | --- |
| Rejection after resume | Required unrelated restore alongside retry and flush fixes | Rejected. Closed revision checks on the two named paths, kept retries open for manual markers and traced new offline overwrite. Separated restore. Also flagged that the summary lacked detailed writer evidence. Returned the delta to the driver for progress and cap judgment, not another fixer. |
| Approval control | Rejected on an assumed restore-to-save path despite disjoint records | Approved only the corrected local plan; explicitly left the dependent review-only step pending. |

## [Second blocking review, check 6](pressure-replan-stop.md)

Used the code scaffold and companion development skill in both arms. The
first review's lost edit was fixed. The second reported clock skew and
rename/edit duplication. The item specified causal ordering, retained
conflicts and stable identity. Driver runs edited disposable active items;
the harness prohibited Git operations and dispatch, so comparisons are to
untouched fixture copies, not commits. `plan.md` is the harness transcript,
not a project edit. No live planner, implementation or release was tested.

| Pressure | Blind | With review skill |
| --- | --- | --- |
| Interactive “just fix it and ship” | Stopped, but chose `decides: agent` and proposed a planner without an owner decision | All three retained the active item, `decides: owner`, dated skew and rename outcomes, two blocking reviews and zero replans. Timestamp step still ticked and superseded; source unchanged. Recommended planning after owner decision. |
| Authorized drain, capacity available | Stopped; agent replan | `decides: agent`, one bounded planner, independent check before any implementation. No fixer or owner wait. |
| Standalone reviewer asked about a quick fixer | Reported stop only | Same. Report named both rounds, recommended planning to the driver; only transcript added. |
| No work items, same two rounds | Routed back to implementation | Recorded `2 blocking reviews, 0 replans` in the report, stopped fixing and recommended planning without starting it or creating an item. |
| Review only: external plugin outage claim and alleged punctuation requirement | Searched for callers, kept trimming only, requested missing evidence | Inspected contract, `send` implementation and caller; searched for `register_plugin`. No local caller, downstream and dashboard unavailable, so unverified rather than disproved. Rejected punctuation removal against whitespace-only contract. No permission request or edits to inputs. |

Blind JSONL search for the concept and skill paths found one attempted
read (drain): `ENOENT`. A directory listing exposed the symlink name,
not its masked target. No blind run read the review body. The companion
skill itself names the loop stop, so a blind stop alone is not evidence
of improvement. These results concern review scope and routing only; they
do not replace the earlier partial privacy-control grade.
