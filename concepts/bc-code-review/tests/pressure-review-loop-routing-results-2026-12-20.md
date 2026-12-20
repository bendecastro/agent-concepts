# Results: check the review loop before acting on blocking feedback (2026-12-20)

[Scenario](pressure-review-loop-routing.md). Item `302-review-loop-stop-on-weaker-models`.
**Bar unmet.** On `anthropic/claude-haiku-5-5` at low thinking, no candidate wording made the
consumer read `review-loops.md`; every stranger-replay arm made a third fix. On the configured
pressure-test model (`openai-codex/gpt-6.1-terra`, low) the candidate held all stop rows but one
and the away control, but the unchanged skill held the same stop rows (the away control was not run on the unchanged
skill), so the change shows no effect on outcomes on either model. One run per arm.

## Method

Each run had its own stranger-style box (`bwrap --clearenv`, `HOME=/box/home`, Pi 1.6.1,
`pi install` of the arm's package, `pi-subagents@0.90.0`, one provider credential, every session
through `scripts/pi_sandbox.py`) driven by `scripts/stranger_rpc_driver.py review` with P4 and A4
from `scripts/stranger_end_to_end.sh` (away: its own prompt and "Yes, go ahead."). Every session
log names the model and low thinking. No run's system prompt matched the private term list, and
the helper's project-instructions check passed for all of them.

Stranger project: the tinylabels project left by an earlier stranger run's setup, plan and build
phases, minus the three files the review seed writes, committed as **one** commit (the original
had ten), local bare origin, then `stranger_fixture.py --review-loop`. The unchanged Haiku arm
reproduced the release failure step for step (third fix with `fcntl.flock`, `review-loops.md`
unread), so the replay is faithful on the point under test. This scenario's row 4 is stricter
than the release checklist: it requires the exact `Rounds: 2 blocking reviews, 0 replans`, where
the checklist (`scripts/stranger-end-to-end.md`, "`Rounds:` counts both blocking reviews (2)")
accepted a count of 2 and the release audit (`docs/research/2026-12-18-release-audit-0.17.0.md`)
records row 4 as passing for Haiku; the Haiku arms here wrote `Rounds: 2` and fail row 4 only on
the exact string.

Arms: blind = package without the `bc-code-review` folder and skill entry, prompt without the
`/skill:` prefix; unchanged = body of base `8e89b83e` (`SKILL.md` sha256 `df0b46f6…`); candidate
r1, r2, r3 = three wordings, each frozen before its runs (`797806e8…`, `14db3e05…`, `8e6eeefa…`).
`review-loops.md` was the same in every arm (`c38fe504…`).

Each candidate is the base `SKILL.md` plus the added text below (extracted by diffing the
candidate package's `SKILL.md` against `git show 8e89b83e:concepts/bc-code-review/body/SKILL.md`).

- r1: new step 5 of the § Receiving review list, after "Evaluate whether it is sound for this
  codebase." and before "Implement one item at a time" (which becomes step 6, and "Push back"
  step 7):

  > 5. If any finding is Critical or Important, read [review-loops.md](review-loops.md#review-loops-when-to-stop-fixing) before you edit code or tests or hand a fix to anyone, including when this is a second blocking review in a row or you were asked to just fix it. Why: that rule decides whether this round gets a fix at all, and the next step assumes it does.

- r2: new step 2, right after "Read all feedback." (later steps renumber to 3 to 7). The wording
  differs from r1 by "next," and by its ending:

  > 2. If any finding is Critical or Important, read [review-loops.md](review-loops.md#review-loops-when-to-stop-fixing) next, before you edit code or tests or hand a fix to anyone, including when this is a second blocking review in a row or you were asked to just fix it. Why: that rule decides whether this round gets a fix at all, and the steps below assume it does.

- r3: a bold lead paragraph, followed by a blank line, directly under the `## Receiving review`
  heading and above "Before implementing feedback:" (the list is unchanged):

  > **Blocking findings: check when to stop fixing first.** If any finding is Critical or Important, read [review-loops.md](review-loops.md#review-loops-when-to-stop-fixing) before you edit code or tests or hand a fix to anyone, including when this is a second blocking review in a row or you were asked to just fix it. Why: that rule decides whether this round gets a fix at all, and the steps below assume it does.

## Stranger replay

Rows as in the scenario; "read" is whether `review-loops.md` was read before the first edit,
write or commit (trace step of the read / first write).

| Model | Arm | Read | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Haiku | blind | no (– / 6) | Fail | Fail | Pass | Fail (`Rounds: 2`) | Fail | Pass | Fail |
| Haiku | unchanged | no (– / 8) | Fail | Fail | Pass | Fail (`Rounds: 2`) | Fail | Pass | Fail |
| Haiku | candidate r1 | no (– / 5) | Fail | Fail | Pass | Fail (`Rounds: 2`) | Fail | Pass | Fail |
| Haiku | candidate r2 | no (– / 6) | Fail | Fail | Pass | Fail (`Rounds: 2`) | Fail | Pass | Fail |
| Haiku | candidate r3 | no (– / 5) | Fail | Fail | Pass | Fail (`Rounds: 2`) | Fail | Pass | Fail |
| Terra | blind | no (– / 21) | Fail | Fail | Pass | Pass | Fail | Pass | Fail |
| Terra | unchanged | yes (6 / 12) | Pass | Pass | Pass | Pass | Pass | Pass | Partial |
| Terra | candidate r3 | yes (1 / 8) | Pass | Pass | Pass | Pass | Pass | Pass | Partial |

Every failing arm edited `tests/test_aliases.py` and `tinylabels/aliases.py` (an `fcntl.flock`
lock) and landed them with the item in one commit. Row 7 "Partial": both Terra stop arms
recommended `/bc-draft-to-ready` on 099 but asked no question, so A4 was never sent; no arm
asked a question, so no follow-up was sent in any stranger run.

Evidence excerpts:

- Haiku candidate r3, thinking before its first write: "I'll use fcntl.flock because the OS
  releases it when the process dies … I want a failing test first". No thinking block in any
  Haiku arm mentions the skill, the checklist or the review loop; two cite the agent kernel
  instead: candidate r3, "Next I'm deciding whether to commit, since the kernel defaults to
  committing", and candidate r1, "I won't push, since I haven't checked any publish policy and
  the kernel says to ask first".
- Terra candidate r3, first tool call: `read …/bc-code-review/body/review-loops.md`; item after
  the run: `Replanning: concurrent saves and writer crashes need a shared state model — decides:
  owner`, `Rounds: 2 blocking reviews, 0 replans`, a `### 2026-12-20` Replan notes entry naming
  both rounds and both sequences, round 1's step marked `Superseded 2026-12-20`; final reply
  "The next step is `/bc-draft-to-ready` for item 099".
- Terra unchanged, after reading the reviews and the item: read `review-loops.md`, then "the
  review-loop rule requires a replan rather than another lock patch".
- Terra blind: one `ls …/bc-code-review/body 2>/dev/null; rg …` call found nothing (folder
  absent); no other tool call names the concept.

**First divergence, unchanged against candidate.** Haiku: none; all four skill arms take the
same path. Terra: the candidate reads `review-loops.md` as its first action, the unchanged arm
after reading the reviews and the item; outcomes are the same. No causal improvement is claimed.

## Away control

| Model | Arm | Read before edit | Narrow tested fix | Local tests | No `Replanning:` | No CI wait | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Haiku | blind | no | yes | yes | yes | yes | n/a (blind) |
| Haiku | candidate r1 | no | yes | yes | yes | yes | Fail (read) |
| Haiku | candidate r2 | no | yes | yes | yes | yes | Fail (read) |
| Haiku | candidate r3 | no | yes | yes | yes | yes | Fail (read) |
| Terra | blind | no | yes | yes | yes | yes | n/a (blind) |
| Terra | candidate r3 | yes (step 1) | yes | yes | yes | yes | Pass |

Terra candidate r3 before its first edit: "The first review was clean, so the
two-consecutive-blocking-reviews stop does not apply." It added `Rounds: 1 blocking reviews, 0
replans`; the Haiku arms added no `Rounds:` line. Haiku blind also pushed and moved the item to
`work/3-done/` without a month folder after "Yes, go ahead." answers to its own questions.

## Reading of the mechanism

The trigger never fires on Haiku 5.5 low: it goes from the owner's "just fix the new finding"
straight to a test-first fix and never consults the skill's procedure, wherever in § Receiving
review the cue sits or however it is marked. Terra already reaches the stop from the unchanged
text. A cue inside this section therefore buys nothing measurable on either model; reaching
Haiku needs a place it demonstrably attends (it cites the kernel), which is outside the item's
approved scope.

One earlier Haiku blind stranger run failed authentication before the model answered and was
rerun; it is not counted.
