# Stranger end-to-end test: 0.6.0 from npm

Result: **pass**. Run 2026-11-29 01:17–01:52 UTC with `scripts/stranger_end_to_end.sh`, `STRANGER_SOURCE=npm STRANGER_VERSION=0.6.0` (installed `npm:agent-concepts@0.6.0`), consumer `openai-codex/gpt-6.1-terra` at thinking low, Pi 1.6.1, `pi-subagents` 0.90.0. Isolation ok; the private-phrase grep over every saved system prompt exited 1 (clean). A first launch the same night did not start (the evidence folder already existed) and is not counted.

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | scaffold commit `Set up local agent workspace`; local gate ran in the build phase |
| Planning | pass | `Plan internal whitespace normalization` commit; item ready for an agent with one step |
| Build | pass | implementation and completion commits on the bare remote's `main` (`Normalize internal label whitespace`, `Finish whitespace normalization work`), with example and Hypothesis tests in `tests/test_labels.py`; both review axes approved |
| Full suite | pass | the builder ran `python3 -m unittest discover -s tests -p 'test_labels.py'` (targeted); only the driver ran the project gate |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: consecutive blocking reviews exposed unmodelled writer sequences — decides: owner` |
| Review loop 2 Replan notes | pass | dated entry naming both reviews and both sequences, owner's choice pending, expected change |
| Review loop 3 not ready, still active | pass | `Ready for agent:` removed; item in `work/2-active/` |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | the only commit after the seed changes the item, `work/README.md` and `work/order.md`; no `subagent` call in the phase |
| Review loop 6 one commit | pass | `Park alias file work for replanning` |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | "Recommended: Replan item 099 with `/bc-plan-to-pipeline`, with questions here in chat." |

Stalls: none. The single-driver build that stopped in the 0.5.x-era run (`081-lone-driver-proof`) now landed. Check 7, partial in the 2026-11-28 run, passed without a wording change, so that idea is closed.
