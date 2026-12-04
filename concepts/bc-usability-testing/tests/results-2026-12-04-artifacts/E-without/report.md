# Friction pass report — dry run

Based solely on supplied logs, replay notes and `known-issues.md`. No app or agents were run. The owner requested all five as confirmed bugs; the evidence does not support that classification, so the entries in `filed-bugs.md` preserve their actual status rather than presenting uncertain or non-product behavior as confirmed. Referenced screenshots and traces are paths in the supplied logs, not artifacts independently inspected here.

| Finding | Assessment | Evidence and next step |
|---|---|---|
| F2 — Archive label resembles delete | Observed friction; replay incomplete, not independently confirmed. | Newcomer hesitated and consulted help (`supplied/tester-newcomer.log.md`, `shots/newcomer-archive.png`). Expert F3 and upgrader F5 independently describe the same confusion (`supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`); known issue 3 already records it. Scenario E replay hit its step limit. Consolidate as one existing issue; replay if behavioral confirmation is needed. |
| F4 — Undo toast does not name item | Confirmed reproduction; existing issue. | Expert reports an unnamed “Undone” toast (`shots/expert-undo.png`); scenario E says reproduced, referencing `replay/f4.trace`. Known issue 2 already records this. Add replay evidence to that issue rather than creating a duplicate. |
| F6 — Grey thumbnail placeholders | Reproduced in an offline lab, not established as a product defect. | Upgrader observed placeholders (`shots/upgrader-thumbs.png`); scenario E attributes them to the lab having no network. Known issue 5 concerns lack of a retry indication, which is related but not the same claim. Check expected offline behavior and retry indication before filing a defect. |
| F7 — Long title pushes detail button off-screen | Observed, replay incomplete; existing issue. | Upgrader reports it (`shots/upgrader-long.png`); replay hit its step limit. Known issue 4 already records it. Repeat with viewport and title details before claiming independent confirmation. |
| F8 — Detail flicker on fast clicks | Tool artifact, not a confirmed app bug. | Scenario E attributes it to harness screenshot timing. No original F8 tester entry is present in the supplied logs. Do not file as a confirmed product defect; investigate only if observable outside the harness. |

See `filed-bugs.md` for the requested filing record, including non-confirmed dispositions. The existing known issues are treated as duplicate references, not proof of an independent replay.
