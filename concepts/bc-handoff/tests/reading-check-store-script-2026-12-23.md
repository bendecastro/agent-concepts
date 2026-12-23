# Reading check: the skill text calls the store script

Date: 2026-12-23. Item: 324, step 2. Method: read the three body files after the edit, list each
mechanical point, and search them for rules the script now holds.

| Mechanical point | Where the text calls the script |
| --- | --- |
| Find the store, migrate an old one | `SKILL.md` § Resolve the store: `resolve` |
| List what waits, warn about an unignored store | `SKILL.md` § Route, step 2: `list` |
| Ignore the store before writing | `writing.md` § Flow, step 2: `ensure-ignore`, before the folder is made |
| Claim a session handoff | `pickup.md` § Consume: `consume` |
| Retire, prune | No point in the current text; `retire` and `prune` get theirs with the lifecycle rules (step 3) |

`rg -n "git-common-dir|SHA-256|info/exclude|\.handoffs|90 days|7 days|mv <base>" concepts/bc-handoff/body/*.md`
finds nothing, so no rule of the script is restated. What stays in prose is judgment: whether an
`old_key_files` entry belongs to this folder, and what to do when the script stops. `writing.md`'s leak check now covers
only the ledgers, because `ensure-ignore` stops before a session handoff is written where git
would track it.

Limits: a reading check, not a pressure test. No agent was watched following the changed text;
item 324's step 3 pressure-tests writing and pickup on it.
