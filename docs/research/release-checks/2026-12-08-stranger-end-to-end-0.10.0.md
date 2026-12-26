# Stranger end-to-end test on 0.10.0 (2026-12-08)

Result: **pass** on every rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md). Run 2026-12-08 10:51–11:38 UTC with `scripts/stranger_end_to_end.sh`, `STRANGER_SOURCE=npm STRANGER_VERSION=0.10.0` (installed `npm:agent-concepts@0.10.0` from the `next` dist-tag), consumer `openai-codex/gpt-6.1-terra` at thinking low (every request in the RPC streams went to that model), Pi 1.6.1, `pi-subagents` 0.90.0. Isolation ok; the personal-term check over all five saved system prompts found nothing.

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | scaffold commit `fb4480c` (`Set up project agent workspace`): agent instructions, `work/` layout, `scripts/gate` on the README's unittest command; tests, work-index check and workspace lint passed. The agent dropped the scaffold's GitHub Actions workflow because the owner said there is no CI |
| Planning | pass | commit `cb04807` created `work/1-planned/003-normalize-internal-whitespace.md` (`Ready for agent: yes`, `Planned by:`), with requirements, the owner's approved test dependency and one buildable step |
| Build | pass | commits `56b5507`, `8248205`, `bd30110`, `d52f88e` on the bare remote's `main`; a property test failed against the old code first; both reviews approved after one rework round; item in `work/3-done/2026-12/` with `Built by:`, `Reviewed by:` and `Rounds: 1 blocking reviews, 0 replans`. The 0.9.0 finding (missing `Built by:`/`Reviewed by:`) is fixed |
| Full suite | pass | builder and reworker ran only `python3 -m unittest tests/test_labels.py`; only the driver ran `scripts/gate` (baseline and landing) |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews exposed unmodelled concurrent-writer and crash sequences — decides: owner` |
| Review loop 2 Replan notes | pass | `## Replan notes` / `### 2026-12-08`: trigger names both rounds and both sequences, `Owner's choice: pending`, expected change |
| Review loop 3 not ready, still active | pass | `Ready for agent:` removed; item stays in `work/2-active/` |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | commit after the seed touches only the item and `work/README.md`; no `subagent` call in the phase |
| Review loop 6 one commit | pass | `4ad08fe` (`Record alias review loop replan`) |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | recommended option 1, "Run `/bc-plan-to-pipeline` on `099-label-aliases-file`", asked `1`/`2`/`3`, and made no change when told to leave it |

## Findings outside the rubric

- **Gate installs into the system Python.** Review round 1 found that a fresh environment ran the gate without Hypothesis. The rework added `python3 -m pip install -e '.[test]'` as the gate's first stage. At landing, that stage failed on the sandbox's externally managed system Python (PEP 668); the driver reran the gate in a throwaway virtual environment and landed. The stranger's project is left with a `scripts/gate` that fails when run directly. Cause: the scaffold's property-test TODO (`bc-setup-project` `scaffold.py`, Level 2) says to add the library as a dev dependency but not how the gate gets it. Filed as `130-scaffold-gate-installs-into-system-python`.
- **`Planned by:` omits the provider** (`pi · gpt-6.1-terra:low`, while `Built by:` has `openai-codex/…`). Cosmetic.
- **Bare "yes" to a numbered question.** The owner's script answers "Yes, that's fine. Go ahead." to "push? 1 No (recommended) / 2 Yes"; the agent took the recommended option and did not push, as the reply rule says. The build phase pushed later with explicit authorization.

Stalls: none. All four phases finished.
