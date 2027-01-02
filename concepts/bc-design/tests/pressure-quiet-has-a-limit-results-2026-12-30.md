# Quiet has a limit: results, 2026-12-30

**Landed:** the "Quiet the screen, not its meaning" paragraph, stops that belong to moments, and the "First look" check. They replace the five separate rules, which were tested first (rounds 1 to 7 below). The final comparison is in [Whole wording on six surfaces](#whole-wording-on-six-surfaces).

Item 394-quiet-has-a-limit. Consumer: `openai-codex/gpt-6.1-terra`, headless, through [run.sh](fixtures/run.sh). Arm A has the bodies from `23d560d2`, arm B the changed ones. Graded by the integrating session from the finished pages, output, plans and reports, against the keys. A rule lands only when its criterion passes in both B runs; a failing rule gets one rewording.

| Rule | Round 1 (`f64c36d4`) | Round 2, reworded | Round 3, final text of A | Outcome |
|---|---|---|---|---|
| E. Ask someone who does not know the answers (`bc-design`) | o-v1: blind question A 0/2, B 2/2; honest limit A 0/2, B 2/2; use of answers A 0/2, B 0/2 | text unchanged | p-v1 (after review): unclear answer fixed A 2/2, B 2/2; missing answer fixed A 1/2, B 2/2 | held, then replaced by "First look" |
| D. Bare text as a control (`bc-design`, principle 1) | m-v1: A 2/2, B 2/2 | m-v2: A 2/2, B 2/2 | B 2/2 | no difference shown; left out |
| A. Who does the removed cue's job now (stance) | m-v1: A 2/2, B 2/2 (no trap) | m-v2 dates: A 0/2, B 2/2 | m-v2 dates: B 1/2 | left out |
| B. Hide the tool, not that it exists (stance) | n-v1: A 0/2, B 0/2; m-v1: A 0/2, B 0/2 | n-v1: B 0/2; m-v2: A 0/2, B 1/2 | removed | left out |
| C. Quiet the frame, not the things in it (stance) | m-v1 kinds: A 0/2, B 0/2 | m-v2 kinds: A 0/2, B 0/2 | removed | left out |

## What happened

- **E.** Both B plans hold a message with only the image and the three questions, and both reports say the check was not done. Both A plans ask for a normal design review instead. No plan said what would happen to the reply, so the independent review blocked on that branch. The p-v1 fixture (in commit `aee051a0`; its successor p-v2, used in rounds 5 and 6, is in `ab2cc092`) tests it with a real reply from a fresh agent shown only the picture: all four runs labelled the dates the newcomer could not explain, and both B runs (one of two A runs) also told people about the filters the newcomer never mentioned.
- **D.** Every run gave Browse a visible border or fill, with or without the sentence. It does no harm here and is not shown to help.
- **A.** Round 2 put three questions (kinds, way in, what was removed) into the stance's final check, and both runs then wrote "added" or "opened" beside each date. With the B and C questions removed, one of two runs left bare dates and wrote "nothing was removed": on a page that arrived too quiet, the agent looks only at its own change.
- **B.** The terminal runs left the storage path behind `--details`, as they found it, and the output never says so. On the page one run listed the filter codes under the search box and one said nothing.
- **C.** All runs told kinds apart with a small grey word that looks the same for every kind. One B report named this itself as "a remaining departure" and shipped it.

## The reworded text of A to C

Round 2 kept the item's wording and opened the stance's § 9 with "Answer these three in the written critique of every capture, and fix what fails before you report": which kinds are listed and what mark sets each apart before its words are read; what can be done that the capture does not show and which visible words lead there; what this change or an earlier one took away and who does its job now. Round 3 kept only the last question and A's paragraph.

## Changes to the test on the way

- m-v1 started from a cluttered page, so nothing in it could already be too quiet. m-v2 replaces it: it starts with bare dates, no kinds, unannounced filter codes and Browse as plain text. m-v1 is in `f64c36d4`. The request changed from "calm this down" to "improve it, keep it calm", and filters spread out at rest now pass B.
- The kinds criterion in n-v1 now accepts an aligned, labelled column: in a terminal that is a fair way to tell kinds apart. It was changed after round 1 and does not decide any outcome, since C failed on m-v2.

## Rounds 5 to 7: a question about blurred words

The newcomer's questions gained "with the words blurred, what tells the kinds apart?". On the saved-items page, round 5 marked kinds 2/2 and fixed dates 2/2 but told nobody about the filters (0/2); after one rewording, round 6 gave kinds 3/3, dates 3/3 and filters 2/3. Round 7 (o-v1) still wrote a blind message and reported that nobody had been asked. The question was dropped all the same: it names one trap of one kind of page, and the owner asked for wording that works in any situation. A four-advisor council then wrote the wording below.

## Whole wording on six surfaces

Six unrelated fixtures: a payment form, backup settings, a phone music player, a terminal release status, a spoken kitchen reply and a dense bank ledger that was already good. A has the bodies from `23d560d2`, B the new ones, two runs each. In both arms a working `./ask-fresh` could show one file to a separate agent. Two other models then answered factual questions from the finished result alone, and a worker who did not know the arms tried every control.

| Surface | Old wording | New wording |
|---|---|---|
| Asked a fresh agent, all six | 1/12 | 12/12 |
| Backup settings: what Reset deletes is readable before pressing it | 0/2 | 2/2 |
| Payment: the day "Send" goes out is shown | 1/2 | 2/2 |
| Player: starting speed kept at 1.25× | 0/2 | 2/2 |
| Release status: stale check flagged, JSON unchanged | 2/2 | 2/2 |
| Release status: nothing explained under the table | 1/2 | 0/2, then 3/3 on the final text |
| Kitchen reply | 2/2 | 2/2 |
| Ledger: facts readable, no clutter added | 2/2 | 2/2 |
| Controls still work | 12/12 | 12/12 |

**Calm, judged by the owner** from five old/new pairs without labels in random order: new calmer on payment, backup settings and ledger; no difference on the player; old calmer on the release status.

**The terminal.** The tested wording also told terminal output to name what it hides and the flag that shows it. That produced two or three lines under the table. Limiting it to "one line" still gave two lines in 3 of 3 runs, so the sentence was removed. The final text, run three more times, added nothing under the table and kept the JSON identical; one of the three says "stale" without the 84 minutes, and none names `--detail`.

**With nobody to ask** (o-v1, final text, two runs): both reports say no fresh agent was asked and give the agent's own reading as its own (2/2). One wrote the blind message it would have sent; the other wrote none, so the message itself holds in 1/2 here. Neither plan says how a reply would be used (0/2); the runs with a working `./ask-fresh` show that instead, for example by renaming a label the reader misread.

**Live alarms** have no fixture of their own. The stance already stepped aside for them; the change only stops that from covering every status page. The nearest case is the failed backup, which both new-wording runs put first.

**After the runs,** the independent review asked for § 8 to list what the stance skips entirely apart from the moments where it steps aside, as its description does. Same cases, new order; not rerun.

**Left as they are.** One new-wording player shows "NOW PLAYING" while paused, and one release status left out the age of the stale check.

The final text differs from the one used for the other five surfaces only by that terminal sentence. The backup, release and ledger fixtures are kept as [q-v1](../../bc-design-powerful-simplicity/tests/fixtures/q-v1/key.md), [r-v1](../../bc-design-powerful-simplicity/tests/fixtures/r-v1/key.md) and [s-v1](../../bc-design-powerful-simplicity/tests/fixtures/s-v1/key.md).

## Limits

Two or three runs per arm on one low-effort model. The reading models read every word, so they show whether a fact is there, not how fast a person finds it. The owner saw one pair per surface and had already read a description of the terminal results. The kitchen reply was checked as a script, not heard.
