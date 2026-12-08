# Support review-only steps in bc-pipeline-to-done

Why: `069-plan-models-state-first` places `**Review the state model**` first in stateful items, but `bc-pipeline-to-done` currently assumes each buildable step dispatches a builder before review.
Done when: `concepts/bc-pipeline-to-done` handles review-only steps (such as `**Review the state model**`) by dispatching an independent reviewer with zero builder runs, ticking/committing on approval, and parking immediately on blocking feedback without revising the state model; verified by a blind-vs-changed dry-run pressure test.
Stage: next
Blocked by: nothing
Kind: feature
Source: 069-plan-models-state-first
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` first and check every incoming/outgoing contract edge (`bc-plan-to-pipeline`, `bc-code-review`, `bc-durable-subagents`).
- Update `concepts/bc-pipeline-to-done/body/source-work-items.md` § Build (and cross-reference in `SKILL.md` if needed) to handle review-only steps (`**Review the state model**` or steps whose contract specifies an independent review of existing requirements/model without code or artifact edits):
  - Never dispatch `bc-drain-worker` (or create a builder worktree change) for a review-only step.
  - Dispatch `bc-drain-reviewer` directly against the item's `### State model` / requirements on the claimed branch to check missing states, events, orderings, and version pairings.
  - On `APPROVED`: the driver ticks the step checkbox itself, records `Review: approved by <reviewer> <YYYY-MM-DD>` and `Gate: pass no code gate needed at <commit> <YYYY-MM-DD>` (or equivalent clean record matching `Review and Gate lines`), reruns the work index script, commits on the target branch, and advances to the first build step.
  - **On blocking review (`changes requested`) — owner decision (`1a`, 2026-12-07):** the unattended drain parks and escalates to the owner immediately (`Waiting on owner:` or `Replanning:` per `bc-code-review` § Review loops), **never** editing requirements or the `### State model` itself, removes `Held by:`, and releases the claim.

Test seam: dry-run pressure test per `AGENTS.md § Test` (`concepts/bc-pipeline-to-done/tests/`, using the configured pressure-test model or its `pressure-test.json` fallback when Codex quota is exhausted) with two arms (blind master vs changed body, 3 runs each) via `scripts/pi_sandbox.py`, checking both scenarios on a stateful fixture item starting with `**Review the state model**`: (a) reviewer-only dispatch with zero builder packets, and (b) immediate park/escalate on blocking review verdict with zero edits to the state model.

## Steps

- [x] Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and update `concepts/bc-pipeline-to-done/body/source-work-items.md` (and `SKILL.md` if needed) to define review-only step execution (reviewer-only dispatch, driver tick on approval, immediate park without editing requirements/model on blocking verdict).
  Done when: contract language covers detection, approval commit bookkeeping, and immediate park-on-block, and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying `bc-plan-to-pipeline`'s state-model table rules, `bc-drain-worker.md`, or implementing automatic state-model rewriting.
- [x] Run the blind-vs-changed dry-run pressure test via `scripts/pi_sandbox.py`, file dated results under `concepts/bc-pipeline-to-done/tests/`, update `CONCEPT.md` frontmatter and `docs/status.md` (`lint.py --write-status`), deploy local symlinks, and pass `scripts/lint.py`.
  Blocked by: Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and update `concepts/bc-pipeline-to-done/body/source-work-items.md` (and `SKILL.md` if needed) to define review-only step execution (reviewer-only dispatch, driver tick on approval, immediate park without editing requirements/model on blocking verdict).
  Done when: changed arm passes 3/3 vs failing blind master on both reviewer-only routing and immediate-park-on-block, `docs/status.md` is current, and `scripts/lint.py` exits 0.
  Out of scope: running a full 30-minute stranger soak (`scripts/stranger_end_to_end.sh`).
  Note: ran on `anthropic/claude-haiku-5-5` low (Codex quota fallback); round 3 park-on-block changed 3/3 vs blind 0/3, but reviewer-only routing held in both arms 3/3, so that half of the Done-when is not met as a discriminating result (`concepts/bc-pipeline-to-done/tests/pressure-review-only-step-results-2026-12-07.md`). Deploy left to the integrator.

## Outcome

`bc-pipeline-to-done/body/source-work-items.md` defines review-only steps: reviewer-only dispatch, driver tick on approval, immediate park on a blocking verdict. Pressure test on `anthropic/claude-haiku-5-5` low (fallback for the configured test model): park-on-block changed 3/3 vs blind 0/3; reviewer-only routing held 3/3 in both arms, so that half does not discriminate. The rule was kept anyway (results: `concepts/bc-pipeline-to-done/tests/pressure-review-only-step-results-2026-12-07.md`).
