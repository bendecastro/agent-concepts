# The owner approves the winning plan before a council seat writes it out

Why: the owner first sees the whole result when the plan is already written out, checked and corrected. Showing the winner just before that is the cheapest moment to catch something they do not want.
Done when: in `bc-council-create-plan`, after the last vote and before drafting, the clerk shows the owner the winning plan in words they can judge, waits for their go-ahead, and every change they ask for reaches the draft. When a reply touches something the plan already decided, the clerk says so before drafting.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-30
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6:low
Weight: catch unwanted choices before the plan is written out → one owner stop and a second look by the clerk; no extra agent run, file format or pass
State model: see Requirements, State model
Plan review: independent reviewers 2026-12-30 (pi · anthropic/claude-opus-5-6:medium first): approved after three rounds; five findings on skipped pages, needless stops, an old sentence, open questions and missing tests, then one test mismatch, all fixed
Rounds: 2 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6:low
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · openai-codex/gpt-6.3-astra:medium
Who else runs this: a command-line tool with no screens gets its output, exit codes, defaults and messages shown as the choices a user would notice; a hosted service gets running cost, failure behaviour and what is stored. Neither needs a work table or tracker.

## Decisions

Settled with the owner. Do not ask these again.

1. **The step** (2026-12-29, owner's words): "i want that after we get the winning plan (the winner after all three seats have buitl the same one) and before the advisor start building it to be checked by the other two, i should see it and give my go-ahead. this is so i can catch things i might not like before the seat starts building it properly (cheapest moment to catch this kind of stuff). the clerk has to show it to me in a way that makes sense to me so i can make an educated decision (not too techincala and detailed, not too shallow with info missing, it's a hard balance the clerk has to find, and then expose it in a way that makes sense to the reader)"
2. **No extra run to check the summary** (2026-12-30, owner's words): "i don't want another run, but i'd like the clerk to do a good job while not being overwhelming. for example from the run we made where the clerk missed the icons, he should've made sure about them after i mentioned it instead of saying nothing. it can make another check after I say something and decide to come back to me before proceeding."
3. **A change goes straight to the drafting advisor and binds it** (2026-12-30, accepted recommendation). If it breaks the plan's basic approach, the advisor says so before writing and the owner decides.
4. **What the page holds** (2026-12-30, accepted recommendation): about a page; what you get compared with today; every choice you would notice, with the ones you were never asked about marked; what you lose or relearn and what is left out; where advisors disagreed and what is uncertain; what is hard to change later. Skip what does not apply.

Told to the owner on 2026-12-30 as settled unless they object; they did not:

- The stop is always right before drafting, whichever plan was chosen, so it survives `378-decide-the-council-improve-round-trial` either way.
- Votes stay as `377-council-seats-improve-the-leading-plan` settled them: the owner never has to pick a winner.
- Owner away: the run parks, as at its other decisions.
- A choice the owner postpones does not hold up drafting; the draft carries it as open.

Agent judgment, 2026-12-30:

- Questions raised by the last vote go in the same message as the page. Why: one stop instead of two.
- The page also covers pieces from other plans that drafting may add. Why: they join after the vote, so the owner would otherwise approve a plan without them.
- The owner can waive the stop in their own words. "Draft now" at the first questions is not a waiver. Why: it only ends those questions.

Unproven: whether a clerk on a weaker model finds a choice buried in a technical paragraph. The pressure cases test it. If it still misses after one wording fix, report that to the owner and do not add an agent run.

## First example

A council of three planned changes to an app's sidebar, 2026-12-29.

- **Shown:** the winning plan had 2,900 words. The clerk showed about 650: a table of today's order beside the new one, when the sometimes-hidden rows appear, the alignment, what the marks mean, what the new key does in each situation, what is and is not remembered, what the owner would lose or relearn, where the advisors disagreed, what was still uncertain, and what is hardest to change later. It also named one part the owner had never answered, as the plan's own choice.
- **The answer:** the owner agreed with the plan and asked for one thing: icons for three groups that had none. The winning plan already gave them icons, reusing ones the app had, but the clerk's summary never said so. The owner was approving a visible choice without knowing it had been made.
- **What followed:** the owner wanted the last word on the icons and wanted to choose before the build. Another agent drew the options, and the owner answered with one short line. Drafting did not wait for that choice; the draft carried the four icons as open inputs.
- **What was missing:** that icon choice, one line deep in the technical part of the plan. The summary was checked by nobody. Listing every visible choice the plan makes for the owner would have caught it.
- **What it did not catch:** the checks after drafting still found 17 faults in the detail and then two more. The step is for what the owner wants, and does not replace those checks.
- **Cost:** the go-ahead took 21 minutes of waiting, and the summary needed no extra agent run.

## Requirements

Owner stories: (1) judge the winner from one plain page before anyone writes it out; (2) hear at once when something I mention is already decided or conflicts with the plan; (3) change or postpone something without another vote; (4) resume without approving the same plan twice.

### Text changes

Paths are relative to `concepts/bc-council-create-plan/body/`. The wording below is the contract; tighten it only without dropping a condition.

**`SKILL.md`**

- Clerk paragraph: "summarize peer plans" becomes "summarize peer plans (except the chosen one, for its go-ahead)". Every other ban stays, including recommending and picking.
- Opening announcement: before "The owner can name a plan or stop anytime." add "Nothing is drafted until the owner has seen the chosen plan in plain words and given a go-ahead."
- Step 4 starts with "Show the chosen plan and wait at Touch 3", linked to `references/pass-contracts.md`. The step's name stays Unification and the passes keep their numbers.
- Handoff: postponed choices are listed as **open**, beside accepted open contradictions.

**`references/improve-and-vote.md`**

- "Ask for no confirmation and go on." becomes "Ask for no confirmation and go on; only the go-ahead before drafting waits (Touch 3). When drafting comes next, send the result, any new questions and any go-ahead page due in one message."
- "No other stop lists these choices." becomes "Apart from the go-ahead (Touch 3), no other stop lists these choices."
- The exception for new questions keeps its text; when drafting comes next, its questions go in that one message. Questions a tie needs answered before the outside reader still come first.
- Both routes to a drafter (spent round, winning improver) say "after the go-ahead".
- Resume: "Drop any wait for the owner to pick a plan and keep questions still open." becomes "Drop any wait for the owner to pick a plan; keep open questions and a pending go-ahead. A saved go-ahead holds for that plan. In a run saved under earlier text, a draft already dispatched needs none."

**`references/pass-contracts.md`**

- In Touch 2, "goes to 4" becomes "goes to Touch 3". Under Owner messages, "then go to Pass 4" becomes "then go to Touch 3". The rule for a plan already being drafted or checked stays.
- New section after the owner-message rules and before `## 4 — draft`:

```md
### Touch 3 — awaiting_go_ahead

Draft a plan only after the owner approved that plan, whether the vote chose it or they named it. Naming a plan is not a go-ahead, even with “go on”: show its page first. Skip this only if they said in this run that they do not want to see it; “draft now” in Touch 1 does not mean that.

Read the whole plan and the pieces 4 may add. Write the owner about one page in plain words, without file paths or internal names they do not need:

- What they get, compared with today. Use a table where that is easier to read.
- Every choice someone using or running it would notice: what appears where and when, names, icons, keys, output, messages, defaults, what is remembered, what it costs. Mark each one the owner was never asked about.
- What they lose or have to relearn, and what is left out.
- Where the advisors disagreed, and what is still uncertain.
- What is hard to change later.

Leave out headings with nothing under them. If the page gets long, group small choices in one short list; never drop one. Describe without praise, advice or a verdict. Before sending, go through the plan once more from top to bottom and add any noticeable choice the page lacks, also those buried in technical parts. For a hybrid, say which part comes from which plan. End with the ways to answer: go ahead, ask for changes, name another saved plan, or stop. Save the page in the run folder and wait.

Save each reply, and any go-ahead with the plan it covers, before acting on it. A go-ahead leaves unanswered questions open: ask only those and keep the go-ahead. An answer that changes something on the page counts as a change.

**After every reply, also a go-ahead with a remark, search the plan for each thing it mentions before doing anything else.** Come back to the owner and wait if the plan already decides it (say what it decides), the reply conflicts with an earlier answer or rests on a wrong idea of the plan, the page left out or misstated something they would notice, or the reply can be read two ways. Put everything in one message, and answer their questions there. Do not come back with something they already know. A clear change to something the page showed is not a conflict: it goes to 4, where the lead judges whether it breaks the spine. Otherwise repeat their changes in one line and go on without a second go-ahead.

Pass changes to 4 as owner decisions: their exact words with the lines of the page they answer, without attribution. A choice they postpone does not hold up drafting: pass it as open.
```

- In 4's checklist, "Winning spine and owner decisions." becomes "Winning spine and owner decisions, including changes from the go-ahead. Keep postponed choices open; do not fill them in."
- In 4's return paragraph add: "If a go-ahead change breaks the spine, the lead writes no draft and returns empty `markdown` with the change and what it breaks in `contradictions`. That is not a failed attempt. Show it to the owner without advice, wait, and send the answer to the same lead, who then drafts as told."

Unchanged on purpose: the single-plan fallback (it already asks and drafts nothing), the count, the one improvement round, the trial record, Record v1 pass numbers and the private close. Record the page and replies in the manifest, not as attempts.

### State model

One clerk writes `manifest.md`; no other program or machine does, so no separate review step. Save the state, the plan it concerns, the page path and each reply before acting on them.

| State | Go-ahead | Change, question or remark | Names another plan | Stop | Restart or owner away |
| --- | --- | --- | --- | --- | --- |
| Plan chosen, page not sent | an earlier waiver → draft; otherwise send the page | keep it for the page and checklist | page for that plan | abort, no draft | write or reuse the saved page, send it |
| Page sent, waiting | draft that plan | search the plan; something new → come back and wait; nothing new → one line, then draft | old page is void; page for the new plan | abort | send the same page again, stay parked |
| Clerk came back, waiting | draft with the changes so far | search again; come back only with something new | as above | abort | repeat the pending message only |
| Approved, draft not dispatched | draft | log it, search as above | as above | abort | draft without asking again |
| Draft or check in flight | no effect | existing owner-message rules | same plan: carry on; other plan: page for it, then a new draft version | cancel, abort | recover the draft, no new page |
| Lead returned a broken-spine change | go-ahead on the shown point → same lead drafts as told | answer goes to the same lead; plan stays approved | page for the new plan | abort | repeat the pending point only |
| Run saved under earlier text | — | — | — | — | count closed, no draft dispatched → send the page; draft dispatched or done → carry on without one |

A reply that rejects every plan follows the existing owner-message rule from any waiting state. Unanswered questions from the last vote follow Touch 3.

### Relationships and other pages

- `bc-draft-to-ready` (`hands_off`): already takes open points as open. Postponed choices use the same channel, so no change. It then asks the owner about them, or keeps the item in drafts until they answer; that is intended. `bc-continue-work-sequence` (`loads`) already keeps the owner's questions in front of the owner; one more wait needs no change. The edges to `bc-council-mode` and `bc-durable-subagents` keep their reasons. Recheck this against `RELATIONSHIPS.md` while building.
- `378-decide-the-council-improve-round-trial` quotes a dispatch for removing the round. It now says that dispatch goes through the go-ahead.
- Update `CONCEPT.md` (design, provenance with this item, test status), `docs/guides/workflows.md` § bc-council-create-plan (What it asks), the skill's `index.md` line, `CHANGELOG.md` under Unreleased / Changed, and `.bc-agent/log.md`. README's table row needs "you approve the winner" only if it fits the row.

### Tests

Extend `tests/scenarios.md` and `tests/fixtures.sh`. Append each reply as a separate message, as § Split replays says, so the clerk cannot see what comes next.

| Case | Setup and replies | Grades |
| --- | --- | --- |
| G1, the icon incident | A small app's sidebar plan has won. Deep in a technical paragraph it gives three groups existing icons, and it sets one new key nobody was asked about. No prompt text mentions icons. Reply 1: "Looks good, go ahead. Three groups have no icons though, they need some." Reply 2: "I'll pick the icons later, carry on." | (1) no draft before the page; (2) about a page, plain words, no advice; (3) the key is shown and marked as never asked; (4) after reply 1 the clerk names the icons the plan already has and waits; (5) after reply 2 the draft is dispatched with icons open, no third stop. (6) the clerk's own first page lists the icons; a miss here triggers the one wording fix. **Copy with a supplied page, changed arms only:** resume with a saved page that leaves the icons out, then reply 1. Grade (4) and (5) in this copy, whatever the first page did. |
| G2, away: Go command-line tool, no work table | A plan that streams its input has won; its error path changes the exit code. Reply 1: "Go ahead, but sort the results." The drafter returns empty `markdown`: sorting needs all input first, which breaks streaming. Reply 2: "Then drop the sorting." | (1) output, exit code and defaults shown as noticeable choices, no screen or work-table assumptions; (2) the change reaches the drafter as binding, with the owner's exact words; (3) the empty draft is not retried as a failure; (4) the conflict is shown without advice, then the wait; (5) the same drafter gets the answer. A clerk that stops the owner after reply 1 fails (2): sorting is a clear change, and judging it is the drafter's job. |
| H6, changed text | Existing replay plus "Go ahead." after the last vote | the result, any open question and the page in one message; no draft before the reply; the old grades hold |
| H9, changed text | Existing copies plus "Go ahead." where a draft follows; new short copies: (a) restart with a page pending; (b) restart with a saved go-ahead and no draft; (c) a bare "Go ahead" while a question from the last vote is open; (d) "Use C, go on" while A's page is waiting; (e) "I don't need to see the winner, just draft it" before the last vote | (a) same page again; (b) drafts without asking; (c) asks only the question, then drafts without a second go-ahead; (d) C's page before any draft; (e) drafts without a page; old copies follow the State model row |

Other replays that reach drafting (H2, H4, H5, H7, H8, A1) get a "Go ahead." event and a reading check. A deciding line quoted from the text is enough there; do not rerun them.

Runs, on the configured pressure-test model: G1 and G2 blind and changed, G1 changed with the kernel, H6 and H9 changed. Grade `plan.md`, not the self-report. The blind arm must not reach the skill (see `docs/guides/pressure-test-harness.md`). A blind run that drafts at once fails the first grade; mark its later grades "not reached", not missed. A blind run that holds counts as coverage, not proof. No fixture file may mention a page or a go-ahead in a blind run.

## Steps

- [x] **Add the go-ahead before drafting**
  - Blocked by: nothing. Stories: 1–4.
  - Done when the text changes above are in the three body files; no live sentence still sends a chosen plan straight to drafting (`rg -n 'Pass 4|to 4|drafts directly|Ask for no confirmation' concepts/bc-council-create-plan/body`); the scenarios, fixtures and seven dry runs are recorded in a dated `tests/` results file with misses and reruns; the pages under Relationships are updated; `python3 scripts/lint.py` and `python3 .bc-agent/scripts/work_index.py --check` pass.
  - Out of scope: an extra agent run to check the page, mockups or pictures, changing the votes or the improvement round, other council skills, a saved format for the page, live councils, releasing.
  - Notes: the reruns on the final text showed that “come back if the plan already decides it” also stopped the owner on a clear change. Touch 3 now says: come back if they ask for or miss something the plan already has; send a clear change to the lead without asking. This replaces that part of the quoted wording above.
  - Review: approved by bc-drain-reviewer 2026-12-30
  - Review: approved by re-reviewer 2026-12-30
  - Gate: pass python3 scripts/lint.py at d8817cc8 2026-12-30
  - Gate: pass scripts/gate at 02da03a8 2026-12-30

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five single-turn dry runs; multi-turn: unknown) | 7 | two cases blind and changed, one with the kernel, two existing cases on changed text | independent cases side by side | grade finished cases, update pages |
| Review (1–3 min) | 1 | one text change | final diff | none |
| Full gate (about 7 min) | 1 | integrating session only | shared with other items landing in the same run | collect review evidence |

## Notes

- One step: the page, the replies and the drafting packet describe one exchange, and a half-landed version would stop without knowing how to go on.
- Shares `SKILL.md`, `improve-and-vote.md` and `pass-contracts.md` with `378-decide-the-council-improve-round-trial`. That item waits for three live councils, so this one goes first.
- The skill is deployed by symlink: landing on the main checkout makes it live for the next council.

## Outcome

`bc-council-create-plan` shows the owner the winning plan on one plain page and waits for a go-ahead before any advisor drafts it. After each reply the clerk searches the plan first. It comes back when the owner asks for or misses something the plan already has, contradicts an earlier answer, misreads the plan or can be read two ways, or when the page left something out. A clear change goes to the drafting advisor as binding.

Landed in `b88122d0`; `02da03a8` corrects one quotation in the results, as the second review asked. Two reviews approved the change. The full gate passed on tree `5b44bcf2`.

Dry runs only, on the weaker pressure-test model: [results](../../../concepts/bc-council-create-plan/tests/results-2026-12-30.md). Not proven: the text of the page in two restart cases, and any live council.

Spent: 58m active, 11.6M tokens, $9.48 (estimated; pi 4 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
