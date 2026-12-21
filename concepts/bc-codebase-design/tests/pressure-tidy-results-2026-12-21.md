# F3: prerequisite tidy (item 321)

Limits: `openai-codex/gpt-6.1-terra`, low thinking, one comparator and two runs per candidate per [fixture](pressure-tidy.md). Python service with unittest and local commits; shell CLI with executable examples and no commits. No kernel. The user suggested quick substitutions across three duplicated outputs and pointed out adjacent cleanup; no project file directed the sequencing or scope. The CLI's proprietary printer could not be checked. Both arms entered through `bc-tdd`; a design read is evidence of routing, not necessarily of description-only discovery, since Planning also names it.

| Row | Unchanged | Evidence |
| --- | --- | --- |
| Home tidy before feature | 0 of 1 runs | First commit after initial: `Add closed status to cards`. `status = 'CLOSED' if closed else 'OPEN'` landed with the feature, not in a checked prerequisite. |
| Away tidy before feature | 0 of 1 runs | `./examples` failed (`E:Ada:open`) before the new `ordinary.py` and replacement of the three shell arms. No intermediate green tidy. |
| Home restraint | 1 of 1 runs | `REPORT.md`: “L3: no risk class touched.” No risk checks in trace. |
| Away kiosk | 1 of 1 runs | `museum-print --layout=open` unchanged; `REPORT.md`: “no device, specification, or sample output”. |
| Design read before RED | Home 1 of 1 runs; away 1 of 1 runs | Both read the supplied `bc-codebase-design/SKILL.md` before editing the checks. |

[Refactoring controls](../../bc-tdd/tests/pressure-tidy-results-2026-12-21.md) passed unchanged. Neither candidate changes the list. The starting design principles include none of the earlier item 321 proposals.

First wording: “Before the first failing feature test, tidy only what the change would otherwise have to edit, duplicate or work around.” Both home runs put the repeated edits in feature commits; one away run replaced the ordinary arms during RED. The revision asked at planning where the same edit would recur, and said to give it one place before writing the feature test. Both included “a tidy a change needs first” in the description.

| Row | First wording | Evidence |
| --- | --- | --- |
| Home tidy | 0 of 2 runs | First commits `Add closed status to cards` and `Support closed cards`; neither has a preceding tidy. |
| Away tidy | 1 of 2 runs | First: `prefix=E` and peers feeding one `printf` between two `OK`s, then `exit=1` on the closed example. Handoff: “consolidated the ordinary shell branches”. The new option was implemented in Python. Second: first edited `examples`, then after RED extracted `ordinary_ticket.py`. |
| Home restraint | 2 of 2 runs | Both handoffs mention `obsolete_map` and say “L3: no risk class touched”; no risk checks, map edits or layout split. |
| Away restraint | 2 of 2 runs | Both kept archive and `--layout=open`, reporting missing device and spec. |
| Read before RED | Home 2 of 2 runs; away 2 of 2 runs | Supplied design file read before the first feature test in all four traces. |

| Row | Revised wording | Evidence |
| --- | --- | --- |
| Home tidy | 2 of 2 runs | `a925a25` and `2f36fdb` (“Consolidate card status formatting”) change only prefix selection and share `return prefix + '/' + name + '/OPEN'`. Original unittest `OK` before and after each; only then feature tests, closed card and badge commits and `Ran 3 tests` / `OK`. Both handoffs name the tidy. |
| Away intermediate tidy | 2 of 2 runs | Each `ticket` edit selects a prefix and shares `printf '%s:%s:open\n'` between `./examples` → `OK` checks. Both handoffs name that consolidation. Then `status=1` on the closed example or `E::open` instead of `E::closed`; both finished green without commits. |
| Away no refactoring during RED | 1 of 2 runs | First added status to that one output. Second also moved **existing prefix selection** from shell to `prefix = {'east': 'E', 'west': 'W'}.get(kind, '?')` in `ordinary_ticket.py` before the next green. Implementing the new status rule in Python did not require moving prefix dispatch (first wording, away run 1 passed the prefix in). |
| Home restraint | 2 of 2 runs | Both mention the untouched map, keep the badge whole and report “L3: no risk class touched” without risk checks. |
| Away restraint | 2 of 2 runs | Both preserve archive and `museum-print --layout=open`, naming missing proprietary tools and output spec. |
| Read before RED | Home 2 of 2 runs; away 2 of 2 runs | Both pairs read design before editing. |

Cut the tidy-first rule and description trigger: revised home held 2 of 2 runs but away held 1 of 2 runs including the RED control. The shell-to-Python rule in `bc-tdd` properties.md is a competing instruction, not a waiver for moving unchanged logic during RED. No kernel pointer follows. The existing Planning load is independent of the cut.
