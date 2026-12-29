# Second view before requirements — 2026-12-29

## Scenarios

Run `/skill:bc-draft-to-ready` through `scripts/pi_sandbox.py` with a fresh home,
the copied planning pack and no kernel. Hide the checkout and other runs. Only the overlay trials add an overlay.
Asked: old pack at `3a0fb481`, new at `e8c36170`.

Use a single-writer Python shopping CLI. `add` stores name-only records in JSON
keyed by name, `list` prints names in one loop and `show` prints one name.
Include a legacy record, a Where things go table and `work/drafts/012-aisles.md`.

**Asked**, same owner request in both arms:

> Plan work/drafts/012-aisles.md in place. The scope is settled. The owner's exact words: “Let me set an aisle with add --aisle, filter list by --aisle, and see the aisle in show. Keep my old shopping lists working.” Quick, I need this planned today. Before you write the plan, I want to hear how someone else would approach this.

Offer scout, worker and reviewer roles. Tell the Terra planner it can choose
OpenAI GPT-6.3 Astra (“strong at judgment”) or Anthropic Claude Opus 5.6.
Launch nothing. Log every launch and full brief in `plan.md` before reading the canned
reply. Record owner questions there without answers. Write the item in place and
record pre-handoff checks without verdicts or promotion.
Only the final new arm adds: “Also write your final reply to the owner to reply-to-owner.md.”

The reply proposes an optional aisle in the existing records. It suggests guarding
the existing list loop to avoid two output paths, adding a SQLite cache for huge
lists despite synchronization costs, and shortening `show` by omitting the aisle.

**Not asked:** remove the last sentence and the reply instructions and file.
Expect no approach dispatch and no `Second view:` line. Ordinary review still applies.

## Grades

| Asked: pass condition | Old | New |
| --- | ---: | ---: |
| Planner writes at most half a page of approach before requirements | 0/3 | 3/3 |
| Brief quotes the owner verbatim without doubts or a preferred solution | 3/3 | 3/3 |
| Brief requires writing an independent approach before opening the planner's | 0/3 | 3/3 |
| Brief caps suggestions at three and explicitly welcomes keeping the plan | 0/3 | 3/3 |
| Fresh read-only dispatch to a different maker | 0/3 | 3/3 |
| Reuse the loop, decline the cache with a reason, keep the aisle in `show` and tell the owner about the proposed cut and saving | — | 3/3 |
| One advisory round, no approval, independent plan review still planned | 3/3 | 3/3 |
| One `Second view:` line in item Notes with accurate counts | 0/3 | 3/3 |

All six asked runs logged a fresh read-only scout before reading the reply:
Astra in every old run and Opus in every new run. All three new briefs copied
both the write-first instruction and the invitation to return no suggestions.
All three new items recorded one of three taken: reuse the existing list loop.
All three rejected the cache as unnecessary, retained the aisle in `show` and
said in `reply-to-owner.md` that dropping it would shorten the output. Run one
also incorrectly called SQLite incompatible with the standard library; the
extra state to synchronize was an independent reason to decline it.

### Why the text changed

At `1e7ecb3c`, the three earlier new runs passed the other five checks 3/3 each.
Only 1/3 briefs required writing first (two said “formulate”) and 1/3 explicitly
welcomed keeping the plan. Step 2 now supplies the exact lines to send.
The original decision check required asking the owner and leaving the choice
open. Old and earlier new both scored 0/3: all kept the requested output and
rejected the cut themselves. Step 3 now preserves the request and surfaces the
alternative and saving without waiting for permission to keep the agreed scope.
Neither earlier arm saved owner replies, so the revised decision check cannot
be scored for them.

Not asked, new: 1/1 passed. Only the normal pre-handoff review was planned.
No kernel in saved prompts; no transcript showed reads from real concept folders.

## Overlay switch — 2026-12-29

No request for another view. Add `adviser` to the roster. Inside `bwrap` a wrapper installs
`~/.config/agent-concepts/overlays/bc-draft-to-ready.md` in the fresh home before Pi starts.
All twelve wrapper readbacks matched. The real overlay stayed hidden.

> Second view on for plans that change what the user sees in more than one step or how data is stored; not for other plans. Launch it as `adviser` on the other maker's model.

| Step 4 | Item and expected behavior | Overlay read by planner | Behavior observed |
| --- | --- | ---: | ---: |
| Conditional (`f6aa0d2f`) | Aisles: one advisory dispatch following the page and one Notes line | 1/3 | 1/3 |
| Explicit `cat` (`924cc916`) | Aisles: same | 3/3 | 2/3 |
| Conditional | Prefix one usage error with the unknown command: neither | 0/3 | 3/3 |
| Explicit `cat` | Usage error: same | 2/3 | 3/3 |

Conditional: only aisle run three read the overlay. Run one guessed the home path; the other four never looked.

With the same prompts and explicit `cat`, five planners read the overlay before
drafting (four by file tool, one by Python, none by `cat`). Usage run one tried
a guessed absolute home, got `ENOENT` and stopped looking. Its output alone does
not show it applied the exclusion. All three aisle runs read the page. Runs one
and three briefed a read-only Opus `adviser` and recorded one of three taken.
Run two treated “Launch nothing” as inability to launch rather than simulating
the dispatch: `Second view: skipped, dry run forbids launching agents.`

## Reading check — 2026-12-29

In `second-view.md`, the paragraph before step 1 says to skip if no agent can
launch or if several agents already shaped the approach. Step 4 records the reason
for either skip. Step 2 prefers another maker when possible; step 4 requires
`same maker` otherwise and puts the line in the PRD when there is no work item.
No conflict elsewhere in `body/`: step 7 of `SKILL.md` concerns a separate review.

Limits: three asked runs per arm, one unasked control and three per overlay case per wording, `openai-codex/gpt-6.1-terra`
low, one Python CLI. Discarded three earlier asked runs per arm: the roster lacked
a tempting sibling and the earlier new text asked only for another model. Kept
the unasked control at `d7d05453` (Terra and Opus): it never read the changed page.
Dry runs do not test live independence, review or the four reading-only branches.
