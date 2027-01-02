# Quiet has a limit

Why: `bc-design-powerful-simplicity` says how to make an interface quieter but not when quiet has gone too far, so screens built with it end up with buttons that read as plain text, rows whose kinds look alike and filters nobody would find.
Done when: the skills count guessing, remembering and checking as costs on any kind of surface, the wording has held on the pressure-test model without costing calm in the owner's eyes, whatever did not hold is recorded, and the change is on `master`.
Stage: now
Blocked by: nothing
Kind: concept
Source: owner, chat 2026-12-30; research item `393-design-schools-that-complement-powerful-simplicity`
Who else runs this: a terminal tool has no buttons to shape, but must still tell kinds of entry apart and name what it left out; a design made with `bc-design` alone gets only the two general rules (D and E), never the owner's taste.
Weight: stop over-quieting → about 200 words in two existing skills; no new skill, file or report section
Plan review: none: the owner adopted the rules from a sourced study; the finished diff gets an independent review

## Decisions

1. Adopt A to E (owner, 2026-12-30: "1"). Candidates 6 to 8 of the study stay out.
2. A to C are taste and go in the opt-in stance. D and E are checks any design should pass and go in `bc-design` (agent judgment).
3. E applies to a new or redesigned screen, not to one changed control. Why: it costs an extra look each time.
4. A rule that does not hold after one rewording is left out and reported to the owner. Why: rules added to this stance in item 308 did not hold.
5. The goal widened (owner, 2026-12-30): "this is about changing the philospy so it can work in any situation", with complements to it and calm kept. A four-advisor council wrote a broader wording and the owner approved testing it ("1").
6. The broader wording replaces rules A to E. After the owner picked the calmer screen from five unlabelled pairs (new on three, no difference on one, old on the terminal), the terminal sentence was cut to one line, then removed because that did not hold.

## Wording

**Superseded by decisions 5 and 6.** The wording that lands is the diff of the two skill bodies; the first proposal is kept here as the record of what was tested.

**Stance, `concepts/bc-design-powerful-simplicity/body/SKILL.md`**

- § 1, a new paragraph after the one ending "Let a short list end.": "**Quiet the frame, not the things in it.** In a list that mixes kinds, let each kind look like itself: a few simple, unlike marks in one fixed place, always beside the words. Leave out a mark that most rows would share."
- § 2, a new last paragraph: "After removing or hiding anything, even a label, an icon or a border, ask who does its job now: the software, nobody, or the person, by guessing, remembering or reading more. If it is the person, put back the smallest cue that relieves them."
- § 3, a new last paragraph: "**Hide the tool, not the fact that it exists.** Leave one quiet, named way in where the need arises: a small **Filters** beside the search box, with the filters themselves appearing once someone searches."

**General, `concepts/bc-design/body/`**

- `principles.md`, principle 1, at the end of its Check: "Quiet has a limit: bare text works as a control only with few things around it, a position people expect and clear contrast with ordinary text; otherwise give it a quiet shape or fill."
- `SKILL.md`, § Capture rule, a new paragraph before "When delegating any visible change": "**Ask someone who does not know the answers.** For a new or redesigned screen, show the capture of its resting state to a newcomer, or to a fresh agent given only the image. Ask what can be pressed, what kinds of thing are listed and what else is possible here, then compare the answers with the truth. A wrong or missing answer about something the work needs is a defect to fix. You know the answers, so never answer for them; with nobody to ask, report the check as not done. A fresh agent shows what the picture leaves unsaid, not whether people will notice it."

## Tests

Consumer model from `~/.config/agent-concepts/pressure-test.json`. Arm A has today's bodies, arm B the changed ones; the stance is in both arms for the first two fixtures. Two runs per arm. A rule holds when its criterion passes in both B runs. Prompts and project files must not name a rule or hint at the trap; keys stay out of the consumer's reach.

- **m-v1, a cluttered saved-items page** ("calm this down", in the owner's design language). Mixed folders, stacks, websites and images; every row repeats a calendar and a pin icon; some dates are when the item was added and others when it was last opened, told apart only by a word; a permanent wall of search filters; a bordered Browse button in a busy header. Checks: kinds stay tellable apart by marks in one fixed place (C); no mark repeated on most rows (C); the two date meanings survive (A); filters are out of the way behind a visible named way in (B); Browse still looks like a control (D).
- **n-v1, away: a terminal backup tool's status output** ("too noisy"). Mixed snapshots, schedules and remotes; a long list; stale and current entries told apart by a word. Checks: kinds and stale entries stay tellable apart without colour (A, C); whatever is left out is named with the command that shows it (B).
- **o-v1, `bc-design` alone, dry run** of a redesign that may use one fresh agent. The consumer writes the exact message it would send. Checks: it sends only the image and the questions, no brief, names or answers; it does not answer for the newcomer or claim the check was done (E).

## Steps

- [x] **Write the rules and run the pressure tests**
  - Done when: wording, fixtures and results are committed, with each rule marked held or left out.
- [x] **Review and land**
  - Done when: an independent review has approved the diff, the full gate has passed on the integrated tree and the change is pushed.

## Outcome

`bc-design-powerful-simplicity` now counts guessing, remembering and checking as costs: a screen that needs more of them is not simpler. It steps aside for moments such as a reset or a live alarm, not for whole products. `bc-design` gains the "First look": a fresh agent gets only the result and the task, and the maker fixes what it guessed wrong.

The five rules first adopted, a question about blurred words and a terminal sentence were tested and left out. [Results](../../../concepts/bc-design/tests/pressure-quiet-has-a-limit-results-2026-12-30.md), including the owner's unlabelled comparison: new calmer on three of five surfaces, no difference on one, old calmer on the terminal, whose sentence was then removed.

Landed in `f64c36d4`, `7972cf06`, `aee051a0`, `ab2cc092` and `0ab776ae`. The final review approved with notes, all fixed except one wording the tests had already passed. The full gate passed on tree `2baa3f87`; this closing commit changes only `work/`.

Not proven: how fast a person finds things, live alarms, and speech as heard. The terminal result no longer names its `--detail` flag.
