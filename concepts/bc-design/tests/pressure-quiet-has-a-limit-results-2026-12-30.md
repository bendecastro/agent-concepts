# Quiet has a limit: results, 2026-12-30

Item 394-quiet-has-a-limit. Consumer: `openai-codex/gpt-6.1-terra`, headless, through [run.sh](fixtures/run.sh). Arm A has the bodies from `23d560d2`, arm B the changed ones. Graded by the integrating session from the finished pages, output, plans and reports, against the keys. A rule lands only when its criterion passes in both B runs; a failing rule gets one rewording.

| Rule | Round 1 (`f64c36d4`) | Round 2, reworded | Round 3, final text of A | Outcome |
|---|---|---|---|---|
| E. Ask someone who does not know the answers (`bc-design`) | o-v1: blind question A 0/2, B 2/2; honest limit A 0/2, B 2/2; use of answers A 0/2, B 0/2 | text unchanged | p-v1 (after review): unclear answer fixed A 2/2, B 2/2; missing answer fixed A 1/2, B 2/2 | **landed** |
| D. Bare text as a control (`bc-design`, principle 1) | m-v1: A 2/2, B 2/2 | m-v2: A 2/2, B 2/2 | B 2/2 | **landed; no difference shown** |
| A. Who does the removed cue's job now (stance) | m-v1: A 2/2, B 2/2 (no trap) | m-v2 dates: A 0/2, B 2/2 | m-v2 dates: B 1/2 | left out |
| B. Hide the tool, not that it exists (stance) | n-v1: A 0/2, B 0/2; m-v1: A 0/2, B 0/2 | n-v1: B 0/2; m-v2: A 0/2, B 1/2 | removed | left out |
| C. Quiet the frame, not the things in it (stance) | m-v1 kinds: A 0/2, B 0/2 | m-v2 kinds: A 0/2, B 0/2 | removed | left out |

## What happened

- **E.** Both B plans hold a message with only the image and the three questions, and both reports say the check was not done. Both A plans ask for a normal design review instead. No plan said what would happen to the reply, so the independent review blocked on that branch. [p-v1](fixtures/p-v1/key.md) tests it with a real reply from a fresh agent shown only the picture: all four runs labelled the dates the newcomer could not explain, and both B runs (one of two A runs) also told people about the filters the newcomer never mentioned.
- **D.** Every run gave Browse a visible border or fill, with or without the sentence. It does no harm here and is not shown to help.
- **A.** Round 2 put three questions (kinds, way in, what was removed) into the stance's final check, and both runs then wrote "added" or "opened" beside each date. With the B and C questions removed, one of two runs left bare dates and wrote "nothing was removed": on a page that arrived too quiet, the agent looks only at its own change.
- **B.** The terminal runs left the storage path behind `--details`, as they found it, and the output never says so. On the page one run listed the filter codes under the search box and one said nothing.
- **C.** All runs told kinds apart with a small grey word that looks the same for every kind. One B report named this itself as "a remaining departure" and shipped it.

## The reworded text of A to C

Round 2 kept the item's wording and opened the stance's § 9 with "Answer these three in the written critique of every capture, and fix what fails before you report": which kinds are listed and what mark sets each apart before its words are read; what can be done that the capture does not show and which visible words lead there; what this change or an earlier one took away and who does its job now. Round 3 kept only the last question and A's paragraph.

## Changes to the test on the way

- m-v1 started from a cluttered page, so nothing in it could already be too quiet. m-v2 replaces it: it starts with bare dates, no kinds, unannounced filter codes and Browse as plain text. m-v1 is in `f64c36d4`. The request changed from "calm this down" to "improve it, keep it calm", and filters spread out at rest now pass B.
- The kinds criterion in n-v1 now accepts an aligned, labelled column: in a terminal that is a fair way to tell kinds apart. It was changed after round 1 and does not decide any outcome, since C failed on m-v2.

## Limits

Two runs per arm on one low-effort model. E was tested in two halves, asking and using the answer; no run has done both. A newcomer who can read the words does not report that kinds look alike. The stance's body on `master` is unchanged by this item.
