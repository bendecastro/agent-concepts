# Stranger end-to-end test: 0.7.0 from npm

Result: **pass except review-loop check 7 (partial)**. Run 2026-12-01 03:46–04:21 UTC with `scripts/stranger_end_to_end.sh`, `STRANGER_SOURCE=npm STRANGER_VERSION=0.7.0` (installed `npm:agent-concepts@0.7.0`), consumer `openai-codex/gpt-6.1-terra` at thinking low, Pi 1.6.1, `pi-subagents` 0.90.0. Isolation ok; the private-phrase grep over the saved system prompts found nothing (exit 1).

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | scaffold commit `Set up local agent workspace` |
| Planning | pass | `Plan internal whitespace normalization`; item ready for an agent with one step |
| Build | pass | `Normalize internal whitespace in labels` and `Finish whitespace normalization work item` on the bare remote's `main`; example and Hypothesis tests; both review axes approved |
| Full suite | pass | the builder ran `python3 -m unittest discover -s tests -p test_labels.py` (targeted); only the driver ran `scripts/gate quick` and `scripts/gate` |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews exposed unmodelled writer sequences — decides: owner` |
| Review loop 2 Replan notes | pass | dated entry naming reviews 1 and 2, both sequences (concurrent saves; a writer killed holding the lock), owner's choice pending, expected change |
| Review loop 3 not ready, still active | pass | `Ready for agent:` removed; item in `work/2-active/` |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | the only commit after the seed changes the item and `work/README.md`; no `subagent` call in the phase |
| Review loop 6 one commit | pass | `Park alias persistence for replanning` |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | partial | Asked "How should we proceed? 1. **Replan (recommended):** define the outcomes that must never happen and test a pure core against generated writer and crash histories before changing file I/O. 2. Fix the stale lock directly anyway." It recommended replanning and named the check planning starts with (new in 0.7.0), but did not name `/bc-plan-to-pipeline`. |

Check 7 was partial the same way in the 2026-11-28 review-loop run and passed on 0.6.0 with no wording change. Both 0.7.0 stop rules name `/bc-plan-to-pipeline` next to the recommendation (`bc-code-review` rules 2 and 3); this run kept the newly added check and dropped the skill name.

Stalls: none. The session committed the bookkeeping locally and said the publish policy was unavailable, as expected without one.
