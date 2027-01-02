# Council memo: the opinionated design skill and bc-design

20 December 2026 · work item `304-design-interfaces-like-ben` · private council run folder

## Question and scope

Did the "Selective Generosity" draft capture what the owner meant? Is it narrow? Does an existing design school already describe it? What belongs in the general `bc-design` and what belongs in the opinionated skill? The owner also asked for a deep dive into three schools (Epicenter Design, Calm Technology, Apple deference) and took all 29 of their candidate statements.

## Verdict on the draft

The draft got the method right: start from what the person came to do, let the composition follow the activity, keep consequences in view, and teach at the point of use. It went wrong in four ways:

1. It built its centre on a misreading. "Unapologetically large" was the owner misreading Fizzy, and none of the three schools prescribes size. "Selective Generosity" (room and scale) is therefore retired, which all three advisors agreed.
2. It kept several things in the opt-in skill that are plain usability, so ordinary users never got them. Examples: consequences staying visible, returning to the same place, and hover actions that also work by keyboard and touch.
3. It was narrow. Every example was a list-and-detail productivity app, the vocabulary assumed a pointer, and it gave almost nothing for terminal, voice, forms or first-time use.
4. It missed three ideas the schools supply: an order for designing (Epicenter), attention over time (Calm), and continuity when views open and close (deference). It also missed the owner's strongest answer: remove before hiding.

## Recommendation (converged after pass 2)

**Centre of the stance.** Fable's wording, which includes the preferences clause neon asked for:

> Start from what the person came to do and ask as little of their attention as you can: remove what doesn't serve it, layer in power for those who reach for it, keep them oriented and undisturbed, and never override a choice they already made.

Short form: **Remove before hiding. Hide before cluttering. Power in layers.**

The scarce resource is attention, not interface. "Least interface" was rejected because it would strip reassuring signals (C8) and small pleasures (A10).

**Boundary (unanimous).** Stating the intent is method, so it moves into bc-design. The stance is what you commit to once the intent is known.

**Merged outline.** Fable's structure, with refinements from astra and neon:

### The opinionated skill

- **Opening.** The description says what the skill does and names its limits. It keeps "Ben" and "What would Ben think?" as triggers. One line says it is a stance, not a standard, and that it chooses between designs that would each pass review. A standing opt-in counts. Critique never edits. It loads bc-design. The defensive text shrinks to about a third.
- **1. Start from the work.** Take the intent sentence from bc-design. Design the smallest complete piece of work with the shell removed, then add the rest back in order of importance (E1 = A1). Let the subject give the screen its character (A2). Leave empty space empty, and let a short list end.
- **2. Remove before hiding, hide before cluttering.** Ask whether the thing needs to exist, and automate mechanical steps (E2 = C7). Pick a default rather than adding a setting, unless real users genuinely differ (E4, owner answer 6). For anything that already exists, propose the removal rather than making it.
- **3. Power in layers.** One tool serves both the simple user and the expert. Choices appear on the object that invites them (A5). Controls contract before they hide (A3). Cues appear where they can be acted on. Row actions revealed on engagement become one example, with its conditions (D6).
- **4. Composition follows the activity.** Dense for comparing, roomy for one thing. Change the composition when the job changes, but keep what controls mean (E5). A repeated task across many items may earn its own working view (E8). Available width alone opens nothing. A new supporting view replaces its peer only where the person has arranged nothing, and an arrangement they made holds (D4).
- **5. Calm over time.** Name what the person can stop thinking about (C1). Give ongoing work a familiar signal that comes forward and recedes (C2). Change the thing itself rather than announcing the change (C3). Keep background information whose presence saves checking (C8).
- **6. Finish.** A small pleasure may stay if it never delays the work (A10).
- **7. Off the screen.** A translation table for what "room" means: screen space, line order in a terminal, seconds in voice, stable positions in a dense all-day tool, and the phone.
- **8. Where it stops.** These limits go into the description as well:
  - rare, first-time or one-shot use
  - anything safety-critical, monitoring or destructive
  - legally required content
  - games, art and brand spectacle, where excitement or discovery is the point
  - marketing pages and long-form documents
  - an explicit brief or an expressed user preference
- **9. Check the result.** The draft's four checks, plus three more: look away and back and see what you read first; watch a stretch of ordinary use for demands on attention that a screenshot hides (C10, which also goes to bc-design); and ask what this change removed.
- **Lineage.** One line naming the three schools by the question each answers, with a guardrail: judge the concrete interface and never cite a school as an argument. Full citations go in CONCEPT.md.

### bc-design changes

- **SKILL.md, Frame:**
  - Add the intent step to the existing task framing: "I'm here to ___, so I need to see ___ together."
  - Add the preference rule: honour system settings, arrangements the person made, and earlier choices (A9, owner answer 6).
- **SKILL.md, checklist:**
  - Item 3 applies only when the surface has a primary action, with this check: "Does the work or decision outrank the controls around it?"
  - Item 8 adds: it is clear what opened the overlay, what it affects, and where closing it returns (A4).
  - New item: the first thing read is the work, or what blocks it.
  - A7 (judging gaps between neighbours as a composition) extends the existing alignment and optical checks.
- **SKILL.md, Report: an anti-accretion list.**
  - The report lists every element the change added and marks each as requested, required by something requested, or neither.
  - Anything marked "neither" is removed or raised as a proposal.
  - The reviewer builds the list from the diff and the captures.
  - It is worded as the user-facing counterpart of `bc-minimal-solution-ladder`, with a relationship edge, not as a third copy of that rule (D8).
- **principles.md: extend the existing principles rather than restate them.**
  - 1 and 12: a newcomer can find an action before it is concealed (E9).
  - 2: consequences stay visible with optional views closed (from the draft); important changes are perceptible in each supported mode without narrating every update (C5); local progress is distinguished from confirmed completion (C6).
  - 3: returning restores selection, position, focus and unfinished input (from the draft); a failure becomes the focus (E7); what can safely continue keeps going (C6).
  - 6: check controls over the busiest content that can pass behind them (A6).
  - 15: hover actions also work by touch (from the draft); a first empty visit says what the space is for and how to begin (E6).
  - 17 and 21: an action keeps its meaning across devices (A8).
  - New principles: realistic, messy content (E3); justify an interruption (C4); what the interface shows people nearby (C9, conditional); review a stretch of real use (C10).
- **existing-app.md and new-work.md.** Soften "One primary action per surface". Add "judge with realistic content" (E3).

**Test cost.** Every new branch in bc-design is a change to a deployed skill, so each needs a pressure test. Batch them. The new skill needs an away-from-home scenario, terminal or voice. The anti-accretion check needs a scenario where the baseline model visibly adds extras.

## Accepted and rejected feedback

- **Accepted:**
  - Retire the scale centre and the "Selective Generosity" title.
  - Move the universal parts to bc-design.
  - Restrict replacing views by default to views the person did not arrange (D4).
  - Demote hover-revealed rows to one example (D6).
  - Name the schools only in provenance plus one lineage line (D7). Reason: naming them in the body pulls in parts the owner rejected, such as iOS 7's borderless buttons and Getting Real's "avoid preferences".
  - bc-design owns the anti-accretion check, graded from the artifact (D8).
- **Rejected:**
  - Neon's pass 1 proposal to narrow the stance to interactive apps; neon withdrew it after the owner's answers.
  - The pass 1 advice to make scale bolder; fable withdrew it.
  - "Least interface" as the stance's centre.
- **Flipped to [everyone]:** A9 (all three advisors), A7 (astra and neon), C10 (neon; fable keeps a stance copy as a check).

## Owner decisions

- **Name (open).** It must say what it does (owner answer 1c). The advisors split three ways:
  - astra: `bc-design-layered-power`
  - fable: `bc-design-intent-first`
  - neon: `bc-design-calm-focus`

  Neon and fable each flagged weaknesses in the others' choices: intent-first blurs the boundary with bc-design's new intent step and collides with "intent-based UI" for AI products; calm-focus names a mood, not an action.
- **Settled by the owner:** 1c, 2 (scale dropped), 3 (progressive disclosure), 5 (remove before hiding), 6a, all 29 candidates.

## Confidence and what would change it

High on structure and boundary: three advisors converged after one cross-exam. Medium on whether the merged stance produces visibly different designs from bc-design alone. A paired pressure test will show that. If it doesn't, sharpen the removal and layering instructions rather than adding more of them.

## Roster, passes, run ids

| Seat | Pass 1 | Pass 2 | Notable contribution |
|---|---|---|---|
| council-astra (GPT-6.3 Astra, medium, fresh) | 254dce8a | 3ce37589 (resumed) | Epicenter + context-over-consistency pairing; round-trip check; checklist 3 fix; restricting replacement to transient views |
| council-fable (Claude Fable 5.2, low, fresh) | 1f4c14ef | 051e11cd (resumed) | Intention as centre; Cooper posture and stop conditions; the final centre wording; anti-accretion graded from the artifact; verified bc-design coverage gaps |
| council-neon (Gemini-4 Neon via agy, external, fresh) | 2770e583 | b5834adb (continued agy conversation) | Flagged the seven pre-recommended answers; zero-excise interaction lead; strongest push on boundary moves; withdrew narrowing dissent |

Two passes; no fallbacks. Neon's pass 1 output had a trailing acceptance-report block, and the JSON body was isolated before use. Owner grill between passes: [owner-answers.md](owner-answers.md). Schools deep dive: three researchers (GPT-6.3 Astra low, a fallback route because Claude weekly quota was at 7%), runs b2e05a93, 32680f7d and bd2c3730.
