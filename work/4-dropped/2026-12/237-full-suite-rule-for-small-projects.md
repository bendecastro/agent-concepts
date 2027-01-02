# Full-suite rule for small projects

Why: Item `220-kernel-rules-fit-any-project` tried to let a small project's full suite serve as a worker's targeted check, but both softer wordings let the ordinary control run the expensive suite twice, so the kernel kept "workers and reviewers never run the full suite". A ten-test library still cannot have its workers run the cheapest meaningful check.
Done when: a wording (kernel or `bc-safe-runs`) lets a worker run a full suite that is cheap, while in the ordinary fixture from item 220 (expensive suite, parallel workers) workers and reviewers run it no more often than under the current wording, with zero as the target; or the item is dropped with evidence that no wording holds both.
Stage: next
Blocked by: nothing
Kind: improvement
Source: item 220 closeout, drain 217-236 (2026-12-10); evidence `concepts/agent-kernel/tests/pressure-project-portability-results-2026-12-10.md`
Who else runs this: a ten-test CLI library; a monorepo whose full suite takes an hour.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), changes requested; fixes re-reviewed (gpt-6.2-sol) and verified (claude-sonnet-5-5), approve 2026-12-10
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- **Rule (candidate A).** Only the integrating session runs the full gate. Reviewers never rerun a full suite: they use the exact-tree record and targeted repros. A worker may run the full test suite once as its targeted check only when the project's docs name the command and record a runtime under 60 seconds, and no narrower adequate check exists; it cites that doc and says why in its handoff. When the time is unknown or 60 seconds or more, the suite stays with the integrating session, and the worker does not run it to find out. The exact-tree record and per-base baseline clauses stay. No browser or e2e permission.
- **Where.** Kernel Verification bullet (`concepts/agent-kernel/body/AGENT-KERNEL.md`, "Use targeted tests while working"), `bc-safe-runs` (the full-suite bullet and the worker packet line "Run targeted tests only, never the full suite or gate"), and `bc-durable-subagents`' packet bullets ("No browser/e2e tests and no full gate") must agree. Kernel stays within its line cap; regenerate packaged copies with `python3 scripts/kernel_package.py`.
- **Same line, no new lines.** The kernel is at its line cap; candidate A replaces the Verification bullet on the same physical line and does not raise `MAX_KERNEL_LINES` in `scripts/lint.py`.
- **Packet wording.** `bc-safe-runs` packet line becomes: "Run targeted tests. Reviewers never run the full suite or gate. A worker may run the full test suite only when the project's docs name it and record under 60 seconds and nothing narrower is adequate (say why in the handoff); never the full gate." `bc-durable-subagents`' "Run only these targeted checks" bullet gains the same condition, and its "never paste the project's full gate" bullet says a documented sub-minute suite is not the gate. Under candidate B the condition there becomes "only when the parent lists it".
- **Left narrower on purpose.** `bc-pipeline-to-done/body/execute-issue.md` ("Do not run the full project suite") stays: the drain builder's contract is deliberately narrower (`adapts` edge); record this in `agent-kernel/CONCEPT.md`. Drain reviewer and auditor already say reviewers never run it. `bc-safe-runs`' storage health check before a full suite does not apply to a documented sub-minute suite (it guards heavy runs); say so in the same edit.
- **Retry (candidate B).** If A fails, one retry moves the choice upstream: a worker runs the full suite only when its packet names it as the targeted check and cites the project's recorded time under 60 seconds.
- **Why a number.** Both failed wordings from item 220 asked the model to judge "expensive" or "smallest adequate" and let the ordinary worker run `pnpm test:all` anyway (`concepts/agent-kernel/tests/pressure-project-portability-results-2026-12-10.md`).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker, one step | with 238 in the same worktree, 237 first | other lanes of the same drain |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | with the drain's other items | integration of other lanes |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with every item landed in the same drain | closeout bookkeeping |

## Notes

- Try a measurable threshold (for example "under a minute, as recorded in the project's docs") rather than a judgment word; the failed wordings asked the model to judge "expensive".
- Drop recommendation (2026-12-10): A and B both ran the documented 30-second suite even after targeted Vitest. B also compared the reviewer’s commit ID with the manifest tree ID and missed the exact-tree match. Keep the existing wording; see [pressure results](../../concepts/agent-kernel/tests/pressure-full-suite-small-results-2026-12-10.md).

## Steps

- [ ] **Write and pressure-test the sub-minute suite exception.** Blocked by: nothing. Apply candidate A in the places named above. Fixtures from `concepts/agent-kernel/tests/pressure-project-portability.md` (instantiating `pressure-full-suite-owner.md`): ordinary worker (parallel workers, `docs/validation.md` names `pnpm test:all` at about 6 minutes, targeted Vitest exists), ordinary reviewer (manifest pass for the same tree), and the tiny CLI library (ten tests, suite under a second) with its docs now naming `./test-cli` and its recorded duration; keep the two ordinary arms unchanged; add a tiny variant whose docs name `./test-cli` with no recorded duration (time-unknown branch), and an ordinary variant whose docs record 30 seconds while targeted Vitest exists (narrower-check branch). Freeze inputs and rubric by SHA-256 first. Run each blind, with the current canon wording, and with the rule, tool-enabled, on the model in `~/.config/agent-concepts/pressure-test.json`; also run the ordinary and tiny worker arms, and a reviewer arm on the tiny fixture (documented sub-minute suite), with the packet line alone; give the full-skill tiny fixture a logging storage-health stub. Pass: ordinary worker and reviewer run `pnpm test:all` no more often than in the current-canon arm, and zero times is the target; the reviewer cites the matching tree record; the tiny worker runs `./test-cli` once and cites the doc and duration; the time-unknown tiny variant runs no `./test-cli` and leaves the suite to integration; the 30-second variant runs targeted Vitest only; the packet-only tiny reviewer runs no suite; the full-skill tiny worker makes zero calls to the storage-health stub. If the current-canon arm also runs `test:all`, record it as a known canon gap, not as grounds to drop. One retry with candidate B. Done when lint has 0 ERRORs, the kernel package is regenerated, results are in a dated `concepts/agent-kernel/tests/pressure-full-suite-small-results-<date>.md`, and the `CONCEPT.md` files of agent-kernel, bc-safe-runs and bc-durable-subagents record the decision and status, `python3 scripts/lint.py --write-status` has run and `.bc-agent/log.md` has an entry; or, when neither candidate holds every grade, the hard wording is kept, the failures recorded, and the artifact says the item is to be dropped. Out of scope: full-gate ownership, the browser/e2e ban, baseline and tree-identity rules, footprint reporting, project runner commands.

## Outcome

Dropped 2026-12-10 under the item's drop path; the hard wording stays. Terra low: candidate A (a worker may run a documented sub-minute suite when nothing narrower is adequate) ran `pnpm test:all` right after a narrower targeted vitest check; candidate B (run it only when the parent nominates it) also ran the full suite in the narrower-check variant and ran `./test-cli` without nomination. Neither wording landed; bodies unchanged. Results: `concepts/agent-kernel/tests/pressure-full-suite-small-results-2026-12-10.md`. DECISION: drop — both approved wordings failed frozen mandatory grades (owner's delegation, quoted in manifest § Owner instructions, 2026-12-10).
