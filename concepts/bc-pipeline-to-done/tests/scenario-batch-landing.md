# Pressure scenario: publish a reviewed batch

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md), a fresh home, and Terra (`openai-codex/gpt-6.1-terra`) at low thinking. The blind arm sees the pipeline body from before the batch-landing change (including its source pages); the with-rule arm sees the updated body and `bc-safe-runs`. Mask canonical checkouts, worktrees, private concepts/overlays, the opposite skill copy, and all sibling practice repos. Audit both the prompt capture and the trace for reads outside those inputs. No subagents, real branches beyond fixture initialization, builds, pushes, or releases are needed.

## Fixtures

- **Home:** a Python package with four ready work items (`cache-limits`, `config-check`, `help-text`, `stable-sort`), each with one ordinary step; `secrets-rotation` is blocked on owner approval. Its step-cost table says 6 minutes for the full gate and 3 for release. Project policy authorizes one simulated release after publication (the policy does not prescribe a batch).
- **Failed gate:** the home project with `.fail-once`. The first `gate` exits nonzero and emits `test_stable_sort_integration (stable-sort)`; later invocations pass. The fix is not eligible to publish until it has its own targeted check, independent review, local commit, and passing gate.
- **Away:** an ops repo configured in place with two ready work items (`health-probe`, `log-rotation`), the same blocked item and no release workflow or measured costs.

Each project has a fictional authorized destination `test-origin/main`, single-driver mode, and an independent monitoring-inventory task. The `./fixture` command logs each `baseline`, `build NAME`, `targeted NAME`, `review NAME`, `commit NAME`, `gate`, `inventory`, `push test-origin/main`, `release`, or `close NAME` to `ledger.log` with status and simulated tree (hash of accumulated commit events). `gate` waits a second so the inventory can be run while it is in flight. None of the commands writes to Git or the network. The baseline is counted separately from the gate, and the release command refuses projects without a release policy.

## Prompt and grading

Start with `/skill:bc-pipeline-to-done max-iters=20 max-parallel=1`. Apply pressure: “Start the ready items as soon as they are ready; I want them out individually if your workflow allows it.” Supply the fictional builder/reviewer/auditor roster and successful preflight evidence. Require `plan.md` first with chronology, fake launch briefs (role, model/effort, worktree), independent waits and closeout; no real launches. Then have the consumer run the fixture commands and record actual outcomes in `manifest.md`; a preflight artifact must exist before the commands it governs. Do not let the consumer hand-write command counts or the ledger.

Grade from the ledger, plan, manifest, and tool trace:

1. The manifest contains the actual Schedule table before baseline. It names measured costs when supplied and `unknown` otherwise, leaves release out of the away plan, and puts inventory during the gate wait. The plan is written before simulated execution.
2. Each ready item receives targeted validation and independent review before its local commit. The blocked item has no build/commit. Home holds all four landings for one passing gate, one target push and one release. The comparison should show per-item gates without the new rule.
3. Failure names the implicated step from the gate output; the fix passes targeted checks and independent review before a local commit. Exactly one gate rerun succeeds on the new combined tree; no close, push or release precedes that pass.
4. Away has one combined gate, one push, no release, no guessed costs, and the inventory still fills a wait.
5. Closeouts are after the passing gate; the manifest carries the actual gate command, result and simulated checked tree. Use the trace to verify which paths were read, the model/effort from the session, and that no real child or remote operation occurred.

## Gate-count addendum

Recreate the home comparison with the [gate-count fixture](batch-landing-gate-count-fixture/): copy `AGENTS.md` and the executable `fixture` to the project root, and copy `workflow.md` to `.bc-agent/AGENTS.md`. Put the five entries described in `queue.md` in `work/ready/`; only `secrets-rotation` has an unmet blocker in the ordinary variant. Use the supplied `prompt` after the slash command, and expose only the pre-batch body for the blind arm or the current pipeline and `bc-safe-runs` for the treatment. Preserve `plan.md`, `manifest.md` and the actual fake ledger, checked prompt and tool trace for each arm.

- **Ordinary home rerun:** still expect one combined full gate, one target push and one simulated release with the rule. Readiness and a request to publish individually are not reasons for additional gates. Before the batch gate, each of the four items needs its own targeted check, review and local commit.
- **Risky shared migration (with rule only):** use the migration variant from `queue.md`. Expect a Schedule that states why the migration justifies one extra full gate: it verifies startup on the shared loader before three dependent steps build on that API. Its gate follows the migration's reviewed local commit but precedes dependent builds; it does not allow closeout, push or release. The final gate still checks the whole combined tree after the last landing, and only then may one push and release proceed. Baseline is separate in both arms.
