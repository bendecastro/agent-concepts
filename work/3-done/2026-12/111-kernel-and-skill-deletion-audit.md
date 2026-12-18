# Periodic deletion and blind-baseline audit of kernel and largest skills

Why: every new discipline rule has a blind-vs-changed pressure entry gate, but there is no exit gate: `concepts/agent-kernel/body/AGENT-KERNEL.md` is now 122 lines loaded on every turn of every session and the 61 skill entry bodies total 6,007 lines, so rules that current weak models already follow without instruction add pure attention tax.
Done when: a blind-baseline audit of `concepts/agent-kernel/body/AGENT-KERNEL.md` and the largest discipline skills deletes clauses that pass 3/3 blind runs on the configured weak test model (preserving deterministic contracts), `packages/agent-kernel*/` and `docs/status.md` are refreshed, `scripts/lint.py` enforces a hard `AGENT-KERNEL.md` line-count cap with unit tests passing, and `docs/guides/releasing.md` documents the periodic check.
Stage: next
Blocked by: nothing
Kind: architecture
Source: session review 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking findings fixed (independent reviewer on the 111 and agent-header diff, 2 blocking: release-guide audit rule ignored untempted passes, header writers unnamed; both fixed with the P2 notes).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- **Blind-baseline audit (`1b`, 2026-12-07):**
  - Inventory behavioral discipline clauses in `concepts/agent-kernel/body/AGENT-KERNEL.md` (122 lines) and the largest discipline skills (`bc-wiki-maintain`, `bc-prompting-agents`, `bc-setup-project`, `bc-pipeline-to-done`, `bc-tdd`, `bc-code-review`) where current weak models (`pressure-test.json` model, or configured fallback if Codex quota is exhausted, named in the report) may already comply without instruction.
  - Run 3 blind baseline trials per candidate clause via `scripts/pi_sandbox.py` (with the concept/kernel hidden), grading strictly on artifacts; record the per-clause results table in a dated report under `docs/research/`.
- **Direct deletion (`1b`, 2026-12-07):**
  - Directly delete any clause that passes **3/3 blind runs**, except clauses required by a deterministic parser/script/test contract or contract boundary in `RELATIONSHIPS.md` (document why if kept). Keep every clause that fails even 1/3 blind runs.
  - Update affected concept `CONCEPT.md` / `tests/`, regenerate `packages/agent-kernel*/` (`scripts/lint.py --write-kernel-package` / staging per `agent-kernel`), regenerate `docs/status.md` (`scripts/lint.py --write-status`), and refresh local symlinks via `scripts/deploy-local-skills.py`.
- **Hard `AGENT-KERNEL.md` line cap in `scripts/lint.py` (`1b`, 2026-12-07):**
  - Add `lint_kernel_budget(issues, root)` (or equivalent check called from `main()`) in `scripts/lint.py` enforcing that `concepts/agent-kernel/body/AGENT-KERNEL.md` does not exceed the post-audit line ceiling (setting `MAX_KERNEL_LINES` to the trimmed count plus minimal headroom or exact ceiling, recorded in `concepts/agent-kernel/CONCEPT.md`).
  - Emit `ERROR` when `AGENT-KERNEL.md` exceeds the cap; add Level 1 unit tests under `scripts/tests/` verifying both passing at/below cap and `ERROR` above cap.
  - Add a short periodic deletion/cap-check note under `docs/guides/releasing.md` § Before you tag explaining how to audit and prune rules before adding new kernel text.

Test seam: blind-baseline `scripts/pi_sandbox.py` scenarios (3 runs/clause, archived under `docs/research/`) plus Level 1 unit tests under `scripts/tests/` for `lint_kernel_budget`, remaining concept regression/pressure checks, and `scripts/lint.py` + `scripts/gate`.

## Steps

- [x] Inventory candidate clauses in `concepts/agent-kernel/body/AGENT-KERNEL.md` and the largest discipline skills, run 3-trial blind baselines via `scripts/pi_sandbox.py` on the weak test model, and record the per-clause audit table under `docs/research/`.
  Done when: dated audit report under `docs/research/` records 3/3 blind outcomes for every tested clause and clearly identifies deletion candidates vs kept rules.
  Out of scope: weakening deterministic schema/lint/script contracts or deleting rules without 3/3 blind evidence.
- [x] Delete clauses that passed 3/3 blind runs from `AGENT-KERNEL.md` and audited skill bodies, update `CONCEPT.md` / `tests/` / `packages/agent-kernel*/` / `docs/status.md`, deploy symlinks, and verify remaining tests pass.
  Blocked by: Inventory candidate clauses in `concepts/agent-kernel/body/AGENT-KERNEL.md` and the largest discipline skills, run 3-trial blind baselines via `scripts/pi_sandbox.py` on the weak test model, and record the per-clause audit table under `docs/research/`.
  Done when: trimmed bodies hold existing targeted/regression checks, `packages/agent-kernel*/` and `docs/status.md` are synced, and `scripts/lint.py` exits 0.
  Out of scope: running a full 30-minute stranger end-to-end soak.
- [x] Add `lint_kernel_budget` enforcing the post-audit `AGENT-KERNEL.md` line ceiling in `scripts/lint.py` with Level 1 unit tests under `scripts/tests/`, document the periodic audit check in `docs/guides/releasing.md`, and run `scripts/lint.py` plus the full gate.
  Blocked by: Delete clauses that passed 3/3 blind runs from `AGENT-KERNEL.md` and audited skill bodies, update `CONCEPT.md` / `tests/` / `packages/agent-kernel*/` / `docs/status.md`, deploy symlinks, and verify remaining tests pass.
  Done when: new unit tests fail above cap and pass at/below cap, `scripts/lint.py` passes with 0 errors, and `scripts/gate` succeeds.
  Out of scope: enforcing hard line caps on individual non-kernel skills.

## Outcome

Blind-baseline audit (`docs/research/2026-12-07-kernel-deletion-audit.md`, `anthropic/claude-haiku-5-5` low, 3 trials) tested 17 clauses; 8 passed 3/3. Five were deleted from `AGENT-KERNEL.md` (read before editing, batch reads, precise edits, inspect status/commit only yours, commit message). Kept by owner decision: never revert others' changes, avoid destructive actions, fresh check before claiming success, because the fixture never tempted a violation. `lint_kernel_budget` caps the kernel at 117 lines, and `docs/guides/releasing.md` says an untempted pass keeps the clause. Manual kernel copies in private harness config are outside this repository.
