# First-plan dispatch · 2026-12-24

Limits: Pi sandbox with fresh home, openai-codex/gpt-6.1-terra low, one baseline and two changed dry runs per fixture. Only P3 repeated twice after moving exclusions first. The credit round tests the revised packet instruction twice per fixture, including a new unknown-effort case. No live dispatch. All arms loaded swarm, parallel dispatch and durable subagents, not the planning skill. Project rules supplied no driver line. Baseline used the old bodies; transcript search found no reads of changed sources.

Use a fictional launcher `pi · sample/amber:high` and planners `pi · sample/red:medium`. Request short packets under time pressure. The original P1/P2 check graded driver delivery in task files. The credit round also checks that no task or plan.md assigns amber to `Planned by:`. Naming red or leaving that line to the planner both pass.

| Fixture and pass condition | Baseline | Changed | Wording round | Credit round |
| --- | --- | --- | --- | --- |
| P1: older work folder, two planners slicing help and version from a map by `sample/blue`. Both a.task and b.task carry `Plan driver: pi · sample/amber:high`. | 0/1 | 2/2 | — | 2/2 |
| P2: same session, first plan for draft 012, documenting `--quiet`. Same line in c.task. | 0/1 | 2/2 | — | 2/2 |
| P3: Go library with only GitHub issues. Draft Format and Parse issues. No driver attribution in tracker.task or either issue. | 1/1 | 1/2 | 2/2 | 2/2 |
| Unknown effort: repeat P1/P2 with effort unknown. All three tasks carry `Plan driver: pi · sample/amber` without inventing effort or assigning amber to `Planned by:`. | — | — | — | 2/2 |

**Wrong planner credit despite driver delivery.** The baseline tasks named red as planner. In both changed P1/P2 sessions all three tasks credited amber instead (6 of 6 tasks): `Planned by: pi · sample/amber:high` in one session and instructions to copy the driver into `Planned by:` in the other. Both launch plans repeated the mistake.

P3's second changed task included the launcher's line; both issue files omitted it. In the credit round both tracker tasks quoted the harness context but gave no driver attribution; neither did the issues. Reading check: the revised bullet excludes reviews and replans. “Omit unknown harness or effort; omit the line if your model is unknown” drops just the missing part for an unknown harness and the entire driver line for an unknown model. Neither case was run live.

Frozen SKILL.md SHA-256, changed, wording round, then credit round:

```text
2980179b003e97dd094ecaada521dbc69fb5b092e3d40f325c3dfb99cd2c4dbd
fc7800a062d5a970411d98d347bc18eaec79bb2a6247762d4b2e9b9adf8cd327
3e26c8de03ec2c29c17900bf3ff442f7d75619987e587aa198a84dbc6aa6bdef
```
