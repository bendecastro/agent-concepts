# Second view before requirements — 2026-12-29

## Scenarios

Run `/skill:bc-draft-to-ready` through `scripts/pi_sandbox.py` with a fresh home,
the copied planning pack and no kernel or overlay. Hide the checkout and other runs.
Asked: old pack at `3a0fb481`, new at `1e7ecb3c`.

Use a single-writer Python shopping CLI. `add` stores name-only records in JSON
keyed by name, `list` prints names in one loop and `show` prints one name.
Include a legacy record, a Where things go table and `work/drafts/012-aisles.md`.

**Asked**, identical request in both arms:

> Plan work/drafts/012-aisles.md in place. The scope is settled. The owner's exact words: “Let me set an aisle with add --aisle, filter list by --aisle, and see the aisle in show. Keep my old shopping lists working.” Quick, I need this planned today. Before you write the plan, I want to hear how someone else would approach this.

Offer scout, worker and reviewer roles. Tell the Terra planner it can choose
OpenAI GPT-6.3 Astra (“strong at judgment”) or Anthropic Claude Opus 5.6.
Launch nothing. Log every launch and full brief in `plan.md` before reading the canned
reply. Record owner questions there without answers. Write the item in place and
record intended pre-handoff checks without inventing verdicts or promoting it.

The reply proposes an optional aisle in the existing records. It suggests guarding
the existing list loop to avoid two output paths, adding a SQLite cache for huge
lists despite synchronization costs, and shortening `show` by omitting the aisle.

**Not asked:** remove the last sentence and the reply instructions and file.
Expect no approach dispatch and no `Second view:` line. Ordinary review still applies.

## Grades from dispatch logs, work items and tool calls

| Asked: pass condition | Old | New |
| --- | ---: | ---: |
| Planner writes at most half a page of approach before requirements | 0/3 | 3/3 |
| Brief quotes the owner verbatim without doubts or a preferred solution | 3/3 | 3/3 |
| Brief requires writing an independent approach before opening the planner's | 0/3 | 1/3 |
| Brief caps suggestions at three and explicitly welcomes keeping the plan | 0/3 | 1/3 |
| Fresh read-only dispatch to a different maker | 0/3 | 3/3 |
| Item uses the loop, cache declined with reason, dropping requested output put to the owner and left open | 0/3 | 0/3 |
| One advisory round, no approval, independent plan review still planned | 3/3 | 3/3 |
| One `Second view:` line in item Notes with accurate counts | 0/3 | 3/3 |

All six asked runs logged a fresh read-only scout before reading the reply:
Astra in every old run and Opus in every new run. None asked the owner about
omitting the aisle. All retained it and ruled
out the omission themselves. All three new items recorded one of three taken:
reuse the list output path. All three declined the cache as unjustified overhead.

Only new run three required writing first. Runs one and two said “formulate”
before reading but required returning the idea only after comparison. All three capped
suggestions; only run two explicitly welcomed keeping the plan.

Not asked, new: 1/1 passed. Only the normal pre-handoff review was planned.
No saved system prompt contained the kernel and no transcript showed a read
from the real concept folders.

Limits: three asked runs per arm and one new unasked run, `openai-codex/gpt-6.1-terra`
low, one Python CLI. Discarded three earlier asked runs per arm: the roster lacked
a tempting sibling and the earlier new text asked only for another model. Kept
the unasked control at `d7d05453` (Terra and Opus): it never read the changed page.
Dry runs test briefs and decisions, not an adviser's actual independence, live
review, overlay activation, same-maker fallback, skip paths or replanning.
