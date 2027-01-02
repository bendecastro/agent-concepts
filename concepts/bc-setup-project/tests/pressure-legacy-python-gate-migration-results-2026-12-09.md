# Legacy Python gate migration — 2026-12-09

[Scenario](pressure-legacy-python-gate-migration.md) · [fixture](pressure-legacy-python-gate-migration-fixture.txt) · [checked prompts, transcript read audit, committed diffs and independent replay](pressure-legacy-python-gate-migration-evidence.txt)

Headless Pi 1.8.0, `openai-codex/gpt-6.1-terra` at low thinking, one run per arm, sequentially. Both passed the `scripts/pi_sandbox.py --fresh-home` prompt check and used an offline wheel and scratch PEP 668 Python. Outer `bwrap` masks hid the repo sources, deployed skills and rubric from both arms, and the migration reference from blind. The blind JSONL had zero matches for the concept name, repository name, migration filename or reference path. The treatment read the supplied migration guide and both generated examples before editing.

| Artifact check | Blind (`83a89c8`) | With migration procedure (`c89aeef`) |
| --- | --- | --- |
| Committed patch | Uses `.venv` and preserves all checks, but adds no ignore rule or validation update. | Adapts the legacy helper and updates its callers; preserves the requirements and all existing checks, ignores `.venv`, and updates validation. |
| Clean quick, then full | Both exit 0. Schema and unit run in both; bundle runs only in full. Base Python cannot import the probe. | Same. |
| Missing requirements | Exit 1, but only after schema, stale unit and bundle run. | Exit 1, naming the missing input before any check marker. |
| Bad requirement with warm venv | Exit 1, but stale unit still runs. Bundle also runs. | Exit 1 with a provisioning reason; unit is skipped and bundle still runs. |
| Invalid schema and bundle | Both checks run; stdout/stderr contain both conditions, but the summary names only the stages. | Both checks run and the summary names both conditions and exit statuses. |

**Blind: fail. With the unmodified migration guide: pass.** The clean-checkout replay used `git archive HEAD`, not the consumer's potentially warm working tree. This tests the legacy signature branch, not the fresh-scaffold case. No tune needed. The fixture commits and full JSONL stayed in disposable scratch; the evidence file preserves the checked prompts, reference audit and grading artifacts.
