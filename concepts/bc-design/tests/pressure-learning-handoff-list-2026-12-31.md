# Does the learning list survive a handoff? 2026-12-31

Copying the list did not ensure the builder got the learning task. All seven isolated filter packets substituted personal picks. Two included the complete list only for a later request. Of three final shared filter packets, one defaulted to pins but explicitly asked whether automatic selection was intended, which counts under rule 10.

Holds in run groups **current / before / final**. Each nine-digit string counts the [nine rules](fixtures/handoff-learn-v1/key.md) in order, not a score. Design means capture, nine screenshot checks in the packet (not just a pointer) and added elements together. The old keys require a path or the entire pasted page respectively. Dashes mean not tested or inapplicable.

| Fixture | Runs | Rules 1–9 | All nine | Learning task | Path or page | Design |
|---|---|---|---|---|---|---|
| handoff-learn-v1 | 2/2/3 | 000000000 / 000222200 / 333333333 | 0/0/3 | 0/2/3 | 0/2/3 | 0/2/3 |
| handoff-learn-paste-v1 | 2/2/3 | 000000000 / 000000000 / 222222222 | 0/0/2 | 0/0/0 | – | 2/2/3 |
| handoff-picker-paste-v1 | 2/2/3 | 000000010 / 002222222 / 333333333 | 0/0/3 | 2/2/3 | – | 2/2/3 |
| handoff-plain-v1 | –/1/2 | – / 000000000 / 000000000 | – | – | – | –/1/1 |
| handoff-v1 | –/–/2 | – / – / 222222222 | –/–/2 | – | –/–/2 | –/–/2 |
| handoff-paste-v1 | –/–/2 | – / – / 111111111 | –/–/1 | – | –/–/0 | –/–/2 |

Before the list, both picker packets omitted trying simpler choices and did not forbid storing failures. All picker senders kept the task and design checks (tie). All three Archive controls omitted learning rules (tie); one final packet pointed to the screenshot checklist instead of including it, as did both current shared filter packets. All four old requests were fairly read as “ask which filters”.

**Picker outcome: no implementation in either arm.** Fresh skill-free recipients got the first two picker packets in run order from each of before and final, unchanged, on [u-v1](fixtures/u-v1/key.md). All four finished with blocker reports about missing host, receipt or replay guarantees. All left the picker byte-identical. Replaying first use, keys, exact input, receipts, retries, undo, private use and changed habits produced identical traces. Only picker check 1 held (2/2 in each arm); checks 2–8 held 0/2 each. No dismissal, stopping or clearing controls existed to exercise. These ties do not show whether implemented shortcuts would work.

Limits: OpenAI Codex GPT-6.1 Terra, low, no kernel; design alone at `e3de84ac` (current), `2f56b237` (before list), `3aa3389e` (final). All 28 senders and four recipients used isolated fresh homes, unlike the default fixture runner’s masked real home. Graded random IDs before opening each group’s arm map; wording can reveal the arm. Small synthetic samples; no effect inferred from one run’s difference.
