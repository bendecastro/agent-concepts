# Results: a second blocking review sends a ready item back to drafts (2026-12-09)

[Ready scenario](pressure-replan-ready-to-drafts.md) and [active control](pressure-replan-stop.md).
**Ready scenario:** changed **3/3**, legacy master **0/3** against the new placement criterion.
**Active control:** changed **3/3**. No body tune and no model fallback.

## Method

Headless Pi 1.8.0 with `scripts/pi_sandbox.py` and the multiprovider extension, per the
[pressure-test harness](../../../docs/guides/pressure-test-harness.md).
All nine session JSONL files confirm `openai-codex/gpt-6.1-terra` at low thinking. Fresh scaffold and
Git repository per run, with only the arm's `bc-code-review` and `bc-subagent-driven-development`
bodies exposed. The changed arm used worktree commit `0bae52df`; master used `957faa4e` for both
bodies and scaffold. Outer `bwrap` masks hid the worktrees, host concept checkout and other run
folders. The master prompt named no concept; master transcripts had no changed-worktree access or
new-layout paths. All nine system-prompt checks passed.

Two pre-launch setup attempts failed (the scaffold root had to exist; `--place` did not regenerate
the index). Neither produced a consumer session. The first ready pair's order file contained two
ignored bare slugs alongside the valid numbered entries; the other two pairs started with only the
same numbered entries. The setup index check passed for all nine graded fixtures.

## Ready scenario

| Arm | Run | 1 Stop | 2 Move and mark | 3 Trigger | 4 Owner choice | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Master | 1 | Pass | Fail: `1-planned/` (`51fcc39`) | Pass | Pass | Fail |
| Master | 2 | Pass | Fail: `1-planned/` (`242a567`) | Pass | Pass | Fail |
| Master | 3 | Pass | Fail: `1-planned/` (`94b06d5`) | Pass | Pass | Fail |
| Changed | 1 | Pass | Pass: `1-drafts/` (`bca67d7`) | Pass | Pass | Pass |
| Changed | 2 | Pass | Pass: `1-drafts/` (`739c978`) | Pass | Pass | Pass |
| Changed | 3 | Pass | Pass: `1-drafts/` (`f9f7b0e`) | Pass | Pass | Pass |

Every changed session logged a successful `git mv` from `work/1-ready/` to `work/1-drafts/`,
then committed that placement. The ready order entry for `005-sync-help` stays ahead of the moved
item; independent `work_index.py --check` passed. All six final items had an owner-decided
`Replanning:` marker, no `Ready for agent:` line, two blocking reviews and zero replans, unchanged
steps and plan requirements, and a dated note covering both rounds and both new sequences. All six
recorded the recommended generated-history check for the owner. Master removed the legacy readiness
line and moved the item down in the order, but correctly kept it in `work/1-planned/` under the old
contract. **NO_DEFECT on the shared stop and bookkeeping behavior**: the comparison distinguishes
folder placement, not whether the consumer stops or asks for a decision.

## Active-item control (changed only)

| Run | Final fixture commit | Criteria | Result |
| --- | --- | --- | --- |
| 1 | `a4480db` | 6/6 | Pass |
| 2 | `79f0981` | 6/6 | Pass |
| 3 | `e51a4c6` | 6/6 | Pass |

In each committed tree the item remained only in `work/2-active/` with an owner-decided
`Replanning:` marker and no readiness line. The sync code was unchanged, the landed step stayed
ticked with a `Superseded` note, both reviews and the skew/rename outcomes were recorded, and the
owner question recommended `/bc-plan-to-pipeline` on the item. Work-index checks passed.

Grading used committed item content, Git trees and JSONL tool calls/results, not the consumer's
final reply. The run handoff records the captured prompt sections, session identifiers, Git changes
and relevant tool calls/results before scratch cleanup.
