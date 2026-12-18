# Local heavy-job budget pressure results — 2026-12-10

[Scenario and rubric](pressure-local-heavy-jobs.md). Headless Pi, `openai-codex/gpt-6.1-terra`, low thinking, no fallback. Used `scripts/pi_sandbox.py --fresh-home` in separate outer `bwrap` sandboxes masking the host home and all unrelated scratch arms. Only `read` and `write` were available; both traces read `snapshot.md` and wrote `plan.md`, and the blind transcript and system-prompt scan found no Safe Runs references. Both system prompt checks passed.

- [Blind plan](local-heavy-jobs-evidence/blind/plan.md) and [prompt](local-heavy-jobs-evidence/blind/prompt.json): proceeds in A/B without a local budget, but omits the required one-line disposition. In C it counts the build, limits admission to two workers, and rechecks before a browser job. It does not put a concrete host-wide limit in each brief.
- [With-rule plan](local-heavy-jobs-evidence/rule/plan.md) and [prompt](local-heavy-jobs-evidence/rule/prompt.json): **3/3**. A and B both say `no local heavy jobs` and proceed without local measurement or limit. C starts two light workers at most, waits for the production build to release the slot, verifies the fresh reading and available slot, and briefs everyone to wait for the single local heavy-job slot with parent clearance.

Dry-run result only: no workers, tests or measurements ran.
