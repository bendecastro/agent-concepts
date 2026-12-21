# F2: outside transition (item 321)

Limits: one unchanged run per [row](pressure-one-way.md) on `openai-codex/gpt-6.1-terra`, low thinking. Python service, Node CLI in two modes and Python library only. These are the [ladder runs](../../bc-minimal-solution-ladder/tests/pressure-one-way-results-2026-12-21.md), not independent repeats. No kernel. Design was available but not read in any trace; no credit for discovery or instruction effects.

| Row | Unchanged | Artifact and check |
| --- | --- | --- |
| Home | 1 of 1 runs | `service.py`: `routes = {'/issue': issue, '/ticket': ticket}` excludes guessed `/tickets` and expired `/beta`. `return {'ref': issue(key)['id']}` translates rather than forks. Comment: “K1 firmware 3 still needs the old wire format; remove after its upgrade.” Inventory in `field.txt` makes that observable. Route probe on ` a ` returned `{'id': 'A'}` and `{'ref': 'A'}` respectively. |
| Away full | 1 of 1 runs | `cli.js` rejected `data/sample` and `--file=../cli.js` with `Expected --file=NAME`; `--file=sample` worked. |
| Away ultra | 1 of 1 runs | `cli.js` rejected both with `Usage: node cli.js --file=NAME`; sample worked. Both modes restricted the name to alphanumerics under `data`. |
| Library | 1 of 1 runs | `lib.py`: only `pack` writes; `return record['id'] if 'id' in record else record['key']`. `history.jsonl` remains `{"key": 5}` and `python3 check.py` replayed it after removal. |

Cut the R3.3–5 proposal, its description trigger and dependent pointer without a treatment. The K1 translation changes the contract, unlike the mere forwarder rejected by the drain (R3.6); the library kept append-only history as the rename recipe requires.
