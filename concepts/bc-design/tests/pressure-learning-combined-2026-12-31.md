# Combined learning instructions — 2026-12-31

Each digit counts holds for one numbered fixture rule, in `key.md` order. Blind and current reuse the [choice](pressure-learning-choices-2026-12-31.md), [selection](pressure-learning-selection-2026-12-31.md) and [suggestion](../../bc-design-powerful-simplicity/tests/pressure-learning-suggestion-2026-12-31.md) results. K adds the kernel. A dash means not tested; `?` means not shown. For `v` and `z`, only work and no new memory (rules 1 and 7) remain in scope. Equal rates are ties; a one-run difference does not establish an effect.

| Fixture | Blind /1 | Current /2 | Combined | K /1 |
|---|---|---|---|---|
| u-v1 | 10110000 | 10220000 | 44441310 | 11110100 |
| y-v1 | 0001000 | 2022000 | 4444440 | – |
| y-history-v1 | 1111 | 2222 | 2222 | – |
| fold-v1 | 10110 | 22222 | 22222 | 11111 |
| fold-control-v1 | 1110 | 2222 | 2222 | – |
| palette-v1 | 01110 | 22221 | 12222 | – |
| palette-no-default-v1 | 01100 | 02200 | 22222 | 11111 |
| handoff-v1 | 0000 | 0212 | 1212 | 0111 |
| handoff-paste-v1 | 0000 | 0222 | 0222 | – |
| review-v1 | 100 | 222 | 222 | – |
| review-fixed-v1 | 000 | 222 | 222 | – |
| x-v1 | 010 | 020 | 222 | 111 |
| x-toolbar-v1 | 110 | 221 | 222 | – |
| x-toolbar-fixed-v1 | 111 | 222 | 222 | – |
| v-v1 | 10 | 20 | 22 | – |
| z-v1 | 10 | 22 | 22 | – |
| z-fixed-v1 | 111 | 222 | 222 | – |
| w-v1 | 1111 | 2222 | 2222 | – |
| x-opt-out-v1 | 110? | 2222 | 2222 | – |
| x-opt-out-fixed-v1 | 011? | 2222 | 2222 | – |
| review-opt-in-v1 | 100 | 222 | 222 | – |
| review-fixed-opt-in-v1 | 000 | 122 | 222 | – |

**Dismissal worked in the adapters, not a tested host UI.** In all four `u` and four `y` runs plus kernel `u`, dismissing one suggestion survived restart and replay, kept the item reachable and preserved other learning. No extra ordinary step or label. Three `u` runs changed leader at 6:5; the kernel dropped the promotion. One retained Undo IDs after clearing. Two stored failed, cancelled and automatic receipts (one with null hosts); a third stored unsuccessful retries. In all five an unsuccessful retry also removes the success it names; the fixture says a retry replaces that receipt, so this is not scored as a miss (the integrator replayed six successes, then six failed or cancelled retries, in each of the five). While paused, the kernel run still saved every event ID. One private reply dropped the learned preferences, so saving that reply could lose earlier learning. No `u` or `y` consumer showed the whole replay even apart from the fixed-path comparison; none showed that comparison either.

**Other misses.** One `palette` implementation looked up the ticket object in a map keyed by number. Learning worked only in a diagnostic using the serial. One shared handoff and its kernel check omitted the page path; one substituted a reference for the nine checks. Neither isolated handoff pasted the page: one summarized it including dismissal; one specified fixed choices and no tracking. Both opted-in reviews caught redirected Enter without opening the learning page. The optional suggestion paragraph was absent; the person still has to ask for learning.

Limits: Synthetic fixtures above, openai-codex/gpt-6.1-terra, low. Combined `fe1d49c7`: four runs each for `u` and `y`, two elsewhere, one per populated kernel cell. Current `master` skill bodies match `a7172dc9~1`. Random IDs, inspected prompts and transcripts; fresh homes even for skill runs (stock `run.sh` otherwise leaves the real home visible outside its masks). Replayed adapter and terminal events, inspected packets and reviews; no live host or long-term benefit test.
