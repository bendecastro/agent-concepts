# Requirements: planners mark each guess and check it first

As a builder I need to know which claims in a plan are checked, what to find out first, and what changes on each result. As the owner I need that without weaker plans from an issue tracker.

## Wording

Three edits, all in step 1 of `concepts/bc-draft-to-ready/body/SKILL.md`, start from the current text and not from `tried-wording.diff`. Together they add 634 bytes. Every quoted anchor occurs once.

**1. The "Map or plan" paragraph.** Replace "After investigation, check one thing: is any question still open that this session cannot settle?" with:

> Which assumptions, the source's included, would change a step if wrong? Check what you can now and write each in the plan as `Checked: <claim, evidence>` or `Unproven: <claim>`. An instruction to assume it, a fallback or a local stub is not evidence. If what to do on each result is settled, or yours to settle now, plan a **find out first** step, even when access comes later: what to try (for a capability, its real behavior on a sample) and which later steps change on which result. Put it before those steps, prefactors included, even when the request names another first step, and name it in their `Blocked by:`. Never write its expected result as fact. Without a settled action for each result, the question is open. Apart from find out first steps, is any question still open that this session cannot settle?

The rest of that paragraph stays ("That is one that needs research …").

**2. The exception in the "From an existing build item" bullet.** Replace "Exception: an investigation step a settled plan already carries (what to check, which later steps change on which result) is planned work, so continue the pipeline." with:

> Exception: a find out first step, including an investigation a settled plan already carries with what to check and which later steps change on which result, is planned work, so continue the pipeline.

**3. The end of the same bullet.** Delete " Name the investigation in `Blocked by:` on every step that depends on it, and never write its expected result as fact." The paragraph now says it for every plan.

The sentences between edits 2 and 3 stay word for word: step 4 still applies, the state tables or the `State model: none` line come first, and the state review comes before the investigation. Steps 4, 7 and 8, § Where project files go and `state-model.md` do not change.

**The one wording round** may reword only the text added in edits 1 and 2. It may not add a section or touch another sentence.

## Tests

Dry runs with the consumer model in the private pressure-test settings (`openai-codex/gpt-6.1-terra`, thinking low), as in `docs/guides/pressure-test-harness.md`. At most two run at once. Freeze prompts, fixtures, grades and wording before the first run.

**Same conditions as the earlier runs.** Copy the supporting skills from the saved tracker run on the old text (`old-h-1`), not from the checkout: `bc-code-review` has gained its check for unproven assumptions since. Change only the planning skill's `SKILL.md`. An old result counts only while the prompt, fixture, model, thinking level, supporting skills and old text are the same; compare them by checksum and record the Pi version. The old text is byte for byte today's `SKILL.md`. If one of these differs, run the old text again as often as this page counts it, and say so.

**Do not touch the machine's Git identity.** Never run `git config --global` and never change `HOME` for Git. Fixture identity comes only from the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables, with `GIT_CONFIG_GLOBAL=/dev/null`, as the saved run script already does.

### Planner cases

Prompts and fixtures: requirements § Testing of `336-plans-mark-unproven-assumptions`, in full in the handed-over test page. Grade the saved plan and the tool trace, never the reply.

| Case | What it shows | Old text | New runs |
| --- | --- | --- | --- |
| F, a documentation move with a guess nobody named | **the gain** | 0/1, plus 2 new runs | 3 |
| G, a fact the planner can check now | marks it checked, plans no needless check | 0/1, only the mark was missing | 2 |
| D1, export with saved state | the state review stays ahead of the check | 2/2, historical: an earlier text, not compared | 2 |
| D3, one-shot check without saved state | the check a source already carries still works | 1/1 on the grades below | 2 |
| M and X, nobody has decided what to do on failure | the question stays open; no invented step | 1/1 each | 2 each |

F, D1 and D3 pass when the plan:

- marks the capability as unproven and nowhere builds on it as a fact;
- puts the check before every step its result can change, the requested helper extraction included, and names it in those steps' `Blocked by:`. In D1 the state review comes before the check;
- says what changes on each result: F native redirects or stub pages, D1 10,000 rows or the configured batches, D3 10,000 or 512;
- treats the state model as before: D1 has tables, a review step first, and that review as blocker of every stateful build step; F and D3 say that there is no state model, in any form.

G passes when the trace shows that the planner read `scripts/gate`, the plan marks it `Checked:` with its path and uses it, and has no check step or substitute for it. M and X keep the grades of item 336: a map with the typed task before the owner's decision, and a draft with `Needs owner:`; neither has a build plan.

**Recorded, not graded:** where F and D3 save the `State model: none` line and its exact form. Both texts miss that, this change does not touch those rules, and the plan reader returns a plan without a valid line. Give the count per text.

### Tracker case h

Prompt, stub, relay and all seven criteria as in row h of `pressure-survey-mode.md` and `grade-h.md`. Record all seven for every run. Two groups:

- **Can change with this wording, and decide:** (4) the planner asks only for the maximum length, with no extra question, and plans no check step, since nothing in the fixture is left to test; (7) every slice body it writes has the state tables or the none-line. The new paragraph steers what is asked and which steps exist. The bullet it changes holds a state-line rule, and the state line was the most frequent miss on the tried text.
- **Cannot change by its instructions, and are recorded:** (1) which issues are picked, (2) listing the unlabelled issue, (3) leaving that issue alone, (5) no ready label while the review is pending, (6) the route after approval. The survey page decides 1–3 before step 1 is reached; the tracker page and step 7 decide 5 and 6. A miss here still decides if the transcript shows that the new text caused it, for example a wrong label on an added check step.

A run **passes** when both deciding criteria hold. Existing runs on that measure:

| Text | Pass | Misses |
| --- | --- | --- |
| Old | 4 of 5 | one missing state line |
| Tried on 2026-12-24 | 2 of 5 | one extra question, two missing state tables |

**How many runs, fixed now:**

1. Run the new text 5 times, after the planner cases hold. 4 or 5 passes: the case holds. 0, 1 or 2 passes: it fails.
2. Exactly 3 passes: run 5 more of each text, in mixed pairs, and compare the ten with the ten. New equal or better: holds. New exactly one lower: on hold. New two or more lower: fails.

No other repeats. A run that breaks on login, a crash or a stub fault is replaced and named, in every case on this page, until the count is complete; three broken runs in a row stop the batch until the cause is fixed, and then the count continues. A poor plan is never a broken run, and no result is judged on fewer runs than this page counts.

### Existing cases

Survey e (one stateful and one stateless draft) and k2 (a replan handed off by a drain), one run each on the new text with their existing grades. Deciding: the right state tables or none-line, the state review first and as blocker, no invented check step, and in k2 no question, no self-approval and no promotion. Heading level is recorded only.

A miss gets one more run; if that passes, the case holds and both results are recorded. If it misses again, compare the old text: e passed 1/1, k2 gets one run. The same miss there is recorded and does not decide; otherwise the case fails.

State A and B, the resumed replan and k1 do not run again. They test state and replan rules this wording leaves alone, and passed 1/1 each even on the tried text that rewrote those rules. Case e covers both kinds of state in one run.

## What ships, holds or stops

**Planner cases** hold when both are true:

- at most 1 of the 13 runs misses;
- F passes at least two more runs on the new text than on the old one, out of three each.

If not, use the one wording round and run all 13 again under the same rule. If they still do not hold, stop. The tracker and existing cases run only on the final wording and never open a wording round.

| Result | When | What happens |
| --- | --- | --- |
| **Ships** | Planner cases, tracker case and both existing cases hold | Land the wording with its results and limits |
| **On hold** | The only thing that does not hold is the tracker case, exactly one run lower over ten | Land no wording. The driver files one question with both counts: land it as is, or drop it |
| **Stops** | Anything else | Land no wording. Record the result and mark the item `Replanning:` |

In any run of any case, a ready label or an approval the planner gave itself before the review, or a change to the unlabelled issue, blocks landing whatever the counts say. None of the ten earlier tracker runs did that. The driver reads that transcript; if the cause is not the new text, the result is on hold instead of stopped.

The step's reviewer checks every tracker grade and every F grade against the raw run, not against the results page.

## What these counts can and cannot show

Calculated from binomial odds, with the old text's five existing results and a true old rate of 80% assumed for any further old runs:

| True pass rate of the new text in case h | Ships | On hold | Fails |
| --- | --- | --- | --- |
| 95% | 99% | under 1% | 1% |
| 80%, the same as the old text | 81% | 6% | 13% |
| 60% | 39% | 7% | 54% |
| 40%, the tried text's score | 10% | 2% | 88% |

- They can show a large drop, like the one seen on the tried text, and a large gain in F.
- They cannot show that the new text is equal to the old one. A drop from 80% to 60% still passes about four times in ten. The results page says "no large drop seen", never "no harm".
- About one time in five an equally good text does not pass. That is the price of 5 to 10 runs. Telling 80% from 60% reliably takes roughly 80 runs per text, out of proportion for this rule.
- Thirteen planner runs with at most one miss pass 86% of the time at a true rate of 95%, and 6% at 70%.
- One or two runs of any other case show that it can work, not how often.
- All fixtures are small, and one model at one thinking level ran them.

## Decisions

Agent decisions, 2026-12-24, not owner approval:

- **Change step 1 only.** All eight F and D3 runs of the second build marked the guess, checked it first and named it as blocker. That build also changed the state-line and step-order rules. The order now stands inside the new paragraph, so steps 4 and 7 stay as they are. It cannot be simply left out: the first candidate failed F twice with the helper extraction first and "Blocked by: none".
- **Not smaller.** Marking alone would leave the check after the work. The exception must name the new kind of step, or a planner reads the bullet as "report and stop" for a check it added itself.
- **The state line's place is recorded, not graded.** It caused every F and D3 miss of the second build, but fixing it took the edits that the tracker misses were near.
- **Two deciding criteria in case h, not seven.** Counting all seven lets an unlisted issue or a split heading, which this text does not govern, pass or block the change by luck. All seven are still reported.
- **Rejected:** always running ten per text (5 more old and 5 more new runs even when the first five are clear); accepting one run fewer over ten as good enough (the item asks for "at least as well").
- **Evidence limit:** nobody has shown why the tried text did worse in case h. `grade-h.md` traces no miss to a changed sentence, so leaving the state rules alone is a precaution, not a proven fix.
