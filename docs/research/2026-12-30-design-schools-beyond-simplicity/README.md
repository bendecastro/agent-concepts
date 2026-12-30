# Design schools beyond simplicity

30 December 2026 · work item `393-design-schools-that-complement-powerful-simplicity`

**Question.** Which design schools complement `bc-design-powerful-simplicity`, and which honestly challenge it? The [first research](../2026-12-20-powerful-simplicity/README.md) covered Epicenter Design, Calm Technology and Apple deference. This one looked wider, at the owner's request.

**Answer.** Keep the philosophy and correct one blind spot. It says when to remove and hide, but not how to notice that removal has taken away something people needed. Four researchers worked separately, and all four arrived at versions of the same correction: **be quiet about the surroundings, not about what things are or what is possible.**

## Reports

- [clear-cues.md](clear-cues.md): Norman on signifiers, information scent, Tufte, Bertin and later vision research (S1 to S8).
- [mastery-and-power.md](mastery-and-power.md): how people become experts, direct manipulation, Raskin (M1 to M7).
- [character-and-warmth.md](character-and-warmth.md): Kenya Hara, Morrison and Fukasawa, distinctive appearance, emotional design (H1 to H6).
- [case-against-simplicity.md](case-against-simplicity.md): Norman and Tesler on complexity, feature awareness, cognitive accessibility, seamful design (D1 to D7).

## Merged candidates, best first

The 28 candidates overlap. These are the merged forms.

| | Candidate | Merges | Home | Evidence |
|---|---|---|---|---|
| 1 | **Ask who does the work now.** When removing or hiding something, name who now does its job: the software, nobody, or the person, by guessing, remembering or reading more. If it is the person, put back the smallest cue that relieves them. | D1, M7 | stance § 2 | Practitioner view (Tesler, Norman) |
| 2 | **Hide the tool, not the fact that it exists.** Leave one quiet, named way in where the need arises. | D2, M1, M2, S6, H1 | stance § 3 | Experiments show that hiding lowers awareness and use; the single named way in is inference |
| 3 | **Quiet the frame, not the things in it.** In a mixed list, let each kind look like itself: a few simple, unlike marks in one fixed place, always with the words. No mark that most rows share. | H2, S2, S4, S5, D4 | stance § 1 | Experiments on icon grids and file finding; list rows are inference |
| 4 | **Stop before a control stops looking like one.** Bare text is enough only with few things around it, a position people expect and clear contrast with ordinary text. Otherwise give it a quiet shape or fill. | S3, H3, D5 | general check 1 | One eye-tracking experiment; its three conditions were noticed afterwards |
| 5 | **Ask someone who does not know the answers.** Show the resting screen briefly to a newcomer, or to a fresh agent with no other context. Ask what can be pressed, what kinds of thing are listed and what else is possible here. | S1, H6 | general checks, method | Established vision theory; the fresh-agent version is inference |
| 6 | **Organise before you hide.** Group, align and quieten first. | D3, S7 | stance § 2 | Practitioner view (Norman) |
| 7 | **Make visible facts usable** before adding a control for the same job. | M3 | stance § 3 | Established theory |
| 8 | **Show the limit when it would change the next move**, such as a partial, old or guessed result. | D6 | general check 2 | Theory with prototypes |

Left out of the short list: M4 and M5 (teaching expert routes; useful later, weaker fit), M6 and D7 (stable layouts, already close to the stance's rule on arrangements), S8 (no icon to repair an unclear label; folded into 3 and 4), H5 (character in the repeated act, close to stance § 6).

**Recommendation:** adopt 1 to 5. Candidates 1 to 4 are the missing rules. Candidate 5 is there because `bc-design` already asks whether a newcomer can find each action, and the problems still got through. 6 to 8 are sound but would lengthen a stance whose [earlier additions](../../../concepts/bc-design-powerful-simplicity/tests/pressure-308-results-2026-12-21.md) did not hold under test.

## What the evidence does not support

- **An icon on every fact.** No report found support for repeating the same calendar or pin on each row. In Byrne's experiment, icons shared by half the items lost their advantage (4.20 s, against an average of 3.89 s with blank icons and 3.06 s for a unique simple icon). Correction, same day: that experiment timed finding files in icon grids, so it does not show that a small repeated mark naming a value, such as a calendar beside a date, is harmful.
- **An icon to explain an unclear word.** Unfamiliar phone icons were understood 45% of the time alone, 78% with a label, and the label alone reached 79%.
- **Abandoning simplicity.** The same studies found that starting with less speeds up everyday work.

## Checked by the parent

Opened again and compared with the reports: Byrne 1993; NN/g on flat controls and on hidden menus; Findlater and McGrenere 2010; VisualIDs; Norman, *Living with Complexity*; Tesler; the W3C cognitive guidance; Flamenco; Wolfe and Horowitz 2017; Leung 2009; Kaasten 2002. The quotations and figures behind candidates 1 to 5 matched. Other sources rest on the reports. Books read from unofficial copies are named but not linked.

## Limits

No study tested a calm daily tool over months, or a mixed list like the one that prompted this. Most were short laboratory sessions. None of the candidates has been tried on a real screen yet.

## Owner's picks

2026-12-30: candidates 1 to 5 ("A to E (recommended): four missing rules, plus the check that catches misses"). Built in item `394-quiet-has-a-limit`. Candidates 6 to 8 are not adopted. Tested as separate rules, 1 to 5 did not all hold; a broader wording that covers their aim replaced them ([results](../../../concepts/bc-design/tests/pressure-quiet-has-a-limit-results-2026-12-30.md)).
