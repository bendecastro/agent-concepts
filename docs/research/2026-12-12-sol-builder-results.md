# Sol low or medium for maintenance work?

Use low for bounded edits with clear tests. Keep medium for changes that must reconcile several rules, especially when an omitted diagnostic matters. For failure handling and historical evidence, require explicit edge cases whichever effort builds the change. This is a recommendation, not a settings change.

Low cost less on all six tasks, but the **only extra approval for medium** came from reporting two errors instead of one on an already rejected folder. Neither effort handled the hardest failure paths reliably. The evidence supports a limited trial of low, not a blanket switch or a claim that medium is safer.

## Results after one allowed correction

[Protocol and source revisions](2026-12-12-sol-builder-protocol.md). Each pair received the same request and checks. The first review used Opus 5.5 low; corrected submissions received a fresh full review by Sol medium. Reviewers did not see builder effort, order or the other submission. A pass requires tests and approval. Entries are low / medium. Seconds and estimated dollars include all attempts through approval **or the stop**, not hypothetical fixes after a block. Output tokens are builders only.

| Task | First | Final | Seconds | Estimated USD | Output tokens |
| --- | --- | --- | ---: | ---: | ---: |
| Install guide | pass / pass | pass / pass | 65 / 73 | 0.207 / 0.285 | 1,253 / 1,791 |
| Numbers past 999 | pass / pass | pass / pass | 401 / 379 | 0.560 / 0.638 | 8,339 / 9,912 |
| Duplicate numbers | fail / fail | block / pass | 351 / 473 | 0.436 / 0.574 | 4,344 / 6,693 |
| Provider errors | fail / fail | block / block | 446 / 488 | 0.533 / 0.609 | 6,972 / 10,144 |
| Archived evidence | fail / fail | block / block | 585 / 448 | 0.533 / 0.572 | 6,947 / 9,948 |
| Git history | pass / pass | pass / pass | 376 / 422 | 0.515 / 0.599 | 10,754 / 13,119 |
| **Total** | **3 / 3** | **3 / 4** | **2,223 / 2,285** | **2.784 / 3.277** | **38,609 / 51,607** |

Low saved 15% of estimated spend but only 2.7% of elapsed work. Its first builds saved 182 seconds; corrections took 122 seconds longer, mainly on archived evidence. Excluding grading, the time difference falls to 21 seconds across six tasks. On the three tasks both approved, low cost $1.28 versus $1.52. Charging failed attempts to the batch gives **$0.93 per approval for low versus $0.82 for medium**. That reversal depends on one diagnostic. The cost of getting every task approved is unknown.

## What the tests missed

All 12 first builds passed visible tests and blind review. Both efforts failed the same three withheld suites: zero-padded duplicate wording, fatal-error text on stdout, and showing the committed evidence error alongside an uncommitted edit. A separate diagnostic replay relaxed only those assertions. Both first submissions then passed each affected suite, while all three historical parents still failed and their fixes passed. This does not replace the frozen scores.

All six corrected builds passed the original suites. Five re-reviews blocked. I replayed the union of reported cases on **both** corrected versions, without another fix:

- **Duplicates:** with a ready item numbered 010 and a different 0010 under `3-done/November`, both rejected the malformed month. Only medium also named both conflicting items. Low did not silently accept the index.
- **Provider failure:** both returned success when an error and settlement arrived together after the deadline during a queue wait (0.1 s limit, 0.2 s delay). Neither wrote the final file if the executable was missing or retained an unterminated last record from a crashing process. The ordinary settled-error tests passed.
- **Archive:** both accepted missing proof for a quoted filename and late proof after a copy followed by deletion in a later commit. Both rejected invalid UTF-8 without the committed diagnostic. For an uncommitted month move and edit, both rejected the change, but only low also reported the original missing review. The separate reviewers did not each spot every shared failure.

The second review used a different model and only ran on corrected tasks. These findings do not establish that corrections introduced the defects, that the other three tasks are defect-free, or that one reviewer is better.

## Accounting and limits

| Measured work | Low | Medium |
| --- | ---: | ---: |
| First build + grading + review | 1,544 s / $2.160 | 1,759 s / $2.559 |
| Corrections + grading + re-review | 679 s / $0.624 | 526 s / $0.718 |
| Builders alone, both rounds | 1,743 s / $1.411 | 1,803 s / $1.850 |
| Reviewer sessions | 344 s / $1.373 | 304 s / $1.427 |
| Grading | 137 s | 177 s |
| Builder input / cache reads | 327,962 / 3,684,864 | 444,292 / 4,448,512 |

Totals use unrounded observations. Times sum builder process elapsed time, isolated grading and first-to-last reviewer session timestamps. Token prices are tool estimates, not measured subscription quota. Excludes orchestration, preparation, idle time, exploratory probes and one provider overload before any review content; only the missing review was rerun. Six pairs, one run each, four involving the work index, offline Python fixtures, no live provider soak. Variable machine load alone could explain the small time difference. Repeat across other projects before changing general defaults.
