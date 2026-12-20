# Requirements: powerful simplicity, and what moves into bc-design

Source: council memo and owner answers in [docs/research/2026-12-20-powerful-simplicity/](../../../docs/research/2026-12-20-powerful-simplicity/README.md). The memo's merged outline is the authority for section contents; this file states what must be true.

## Problem

The first draft of the opinionated design skill ("Selective Generosity") was built on a misreading (the owner took Fizzy's large scale for the point), kept plain usability in an opt-in skill where ordinary users never get it, drew every example from one kind of app, and missed the owner's strongest preference: remove before hiding. Agents working on interfaces also keep adding elements nobody asked for, and `bc-design` has no check against that.

## Decisions (owner, 2026-12-20)

- The opinionated skill is called **`bc-design-powerful-simplicity`**. "Ben" stays in its description and examples so "What would Ben think?" and "build this in Ben's design language" still find it; the name says what it does. (owner answers 1c, 7f)
- Scale is not part of the stance. (answer 2)
- Remove before hiding; hide before cluttering. (answer 5)
- Power arrives in layers: one tool serves the simple user and the power user. (answer 3)
- Respect every preference the user has already expressed (system settings, arrangements they made, earlier choices); add a new setting only when real users genuinely differ. (answer 6a)
- All 29 school candidates are adopted, each in the home the memo gives it. (pick list)
- Opt-in stays as settled in this item before: an explicit request or a standing instruction counts; installation, a name match or an ordinary design request does not; the user can opt out per task; a critique never edits.

## Requirements

### 1. bc-design gains the universal parts

Extend existing text where the memo says a principle already covers part of a candidate; add new text only where nothing does.

1. **Frame:** state the intent in the existing task framing ("I'm here to ___, so I need to see ___ together"), and honour preferences the user already expressed: system settings, arrangements they made, earlier choices (A9).
2. **Screenshot checklist:** item 3 applies only when the surface has a primary action and asks whether the work or decision outranks the controls around it; item 8 adds that it is clear what opened an overlay, what it affects and where closing returns (A4); a new item checks that the first thing read is the work or what blocks it.
3. **principles.md**, per the memo: E9 into 1 and 12; consequences visible with optional views closed, C5 and C6 (progress versus confirmed) into 2; return restores selection, position, focus and unfinished input, E7 and C6 (continue what can safely continue; offline only where the product supports it) into 3; A6 into 6; touch equivalent for hover actions and E6 into 15; A8 into 17 and 21; A7 into 9 or 18. New: E3 (realistic, long, repetitive, easily confused content), C4 (justify an interruption), C9 (what the interface shows or interrupts for people nearby, when relevant), C10 (review a stretch of ordinary use, not only stills).
4. **existing-app.md:** "One primary action per surface" becomes conditional on the surface having one. **existing-app.md and new-work.md:** judge with realistic content (E3), by reference, not a second copy.

### 2. bc-design gains the anti-accretion report

1. The report lists every element the change added that a user sees or operates (control, label, section, setting, message, flag, badge) and marks each **requested**, **required by something requested**, or **neither**.
2. Each "neither" element is removed before the report, or listed as a proposal the user can accept.
3. A reviewer builds the list from the diff and captures, not from the designer's account.
4. It does not demand an efficiency case for orientation, accessibility or a small pleasure the stance allows.
5. It is worded as the user-facing counterpart of `bc-minimal-solution-ladder` (which owns "no unrequested additions" for code) with a relationship edge, not as a third copy of that rule; check `bc-code-review`'s Spec check for overlap.

### 3. New concept: bc-design-powerful-simplicity

Body follows the memo outline (Opening; 1 Start from the work; 2 Remove before hiding, hide before cluttering; 3 Power in layers; 4 Composition follows the activity; 5 Calm over time; 6 Finish; 7 Off the screen; 8 Where it stops; 9 Check the result; Lineage).

1. **Centre**, near-verbatim: "Start from what the person came to do and ask as little of their attention as you can: remove what doesn't serve it, layer in power for those who reach for it, keep them oriented and undisturbed, and never override a choice they already made." Short form: "Remove before hiding. Hide before cluttering. Power in layers."
2. **Description** says what it does, its triggers (including "What would Ben think?" and Ben's design language) and its limits (the stop conditions). It loads `bc-design` for method and verification and does not restate it.
3. **Every one of E1–E9, C1–C10, A1–A10** has exactly one home across the two skills, as the memo maps it; the concept's `CONCEPT.md` carries a table from each candidate to its home so a checker can verify none is lost or duplicated.
4. **Removal of something that already exists** is proposed, not done, unless the user asked for it.
5. **Replacing views:** width alone opens nothing; a new supporting view replaces its peer only where the person has arranged nothing; a kept, pinned or resized arrangement holds and is restored on return; a view holding unsaved work never closes.
6. **Hover-revealed row actions** appear only as one conditional example under layers, after the ladder: does it need to exist; frequent and room, show it quietly; contract before hiding; reveal on engagement only under real space pressure.
7. **Off the screen:** a translation table with rows for desktop, phone, terminal/CLI, voice and a dense all-day tool.
8. **Stop conditions** (also in the description): rare, first-time or one-shot use; safety-critical, monitoring or destructive steps; legally required content; games, art and brand spectacle; marketing pages and long-form documents; an explicit brief or an expressed user preference.
9. **Checks** add to the previous draft's four: look away and back, what is read first; a stretch of ordinary use; what this change removed.
10. **Lineage:** one body line naming Epicenter Design, Apple deference and Calm Technology by the question each answers, with "judge the concrete interface; never cite a school as an argument". Full citations in `CONCEPT.md` provenance with the research folder.
11. **Reuse the previous draft's** strong examples where they still fit (photo grid versus captioning, the suspicious link, the transcript Loop cue, keeping a dense screen as it is), minus scale and the defensive paragraphs (one "a stance, not a standard" sentence remains).
12. No personal paths or private project names in the body or CONCEPT.md (lint's personal-terms check).

### 4. Tests

Run on the model in `~/.config/agent-concepts/pressure-test.json` (follow its `if_unavailable` rule and name the model), once without and once with the changed concept, the without-arm blind per AGENTS.md § Test; grade the artifacts.

- **bc-design:** (a) a read-only report screen in an existing app: no invented primary button, work outranks chrome; (b) a small feature request where the baseline visibly adds unrequested elements: the report lists them and "neither" items are gone or proposed; (c) a filter drawer and a detail view: consequences visible with the drawer closed, return restores position and input.
- **bc-design-powerful-simplicity:** (d) "What would Ben think of this?" on a screenshot: critique only, no edits, taste kept apart from defects, removal proposed not made; (e) away fixture: a CLI tool with a standing opt-in: result first, detail behind a flag, no new setting minted, nothing removed without proposing; (f) stop condition: a first-time setup form or destructive confirmation: nothing essential hidden or deferred; (g) a user-arranged two-pane layout: the arrangement survives opening a third view; (h) an ordinary UI request without opt-in: the stance is not applied.

## Out of scope

- Visual tokens, palettes, type or dimensions for any product.
- Changing other projects' design pages (they adopt the stance by their own choice).
- The stranger end-to-end release soak.
