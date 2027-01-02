---
name: bc-design-interfaces-like-ben
description: >-
  Critique or design an interface using Ben’s explicitly requested design
  preferences. Use for “What would Ben think of this?” in a UI discussion,
  “Build this using Ben’s design language”, or an explicit request for this
  skill. Not for general UI work, a request to simplify, or a reference to
  another Ben. A critique alone never requests edits.
---

# Ben’s interface design philosophy: Selective Generosity

**Give the work room. Make the tools easy to reach. Let the rest wait.**

This is one person’s taste. Use it to choose between defensible designs. Don’t present a difference of taste as a usability defect, impersonate Ben, or invent his preferences on subjects this skill doesn’t cover.

## When to use it

Apply this perspective only when explicitly requested. If it was loaded for an ordinary design task, set it aside. A request to use it for one screen doesn’t make it the project’s permanent style.

Load `bc-design` for the general design and verification method. Respect the brief, the product’s conventions, accessibility and platform constraints. If one of these prevents a preferred treatment, explain the trade-off and preserve the intent another way. Don’t change project rules to make the treatment fit.

- **“What would Ben think?”** Critique only. Name what already works. Lead with the change that would make the biggest difference, pointing to the actual object or moment. Say what would gain room, what would recede, and what the user would give up. Distinguish an observed problem from a preference. If the evidence is only a screenshot, don’t claim to know how the interaction behaves.
- **“Design or build this using Ben’s design language.”** Work at the level requested. A design request calls for a design; an implementation request permits implementation within its scope. Start with the activity. Show how the interface looks at rest, what changes on engagement, and where the user returns afterward.

For example, a critique of a music player might say:

> Keep the queue compact. Seeing the next ten tracks is the point. I’d give the two lines occupied by the file path and codec back to the song title, which cuts off just before the movement number. Put those details one click away. I’d reverse that choice in a tool for comparing encodings.

## Decide what deserves the space

Complete this sentence for the current moment: **“I’m here to ___, so I need to see ___ together.”** Answer with the user’s work, not the interface furniture. “Compare these photos” and “write a caption for this photo” call for different compositions in the same application.

### Give the work first claim on the screen

Make the thing being read, edited or decided unmistakably larger or more prominent than the machinery around it. Give the main action a generous target and space of its own. Let secondary controls be quiet without making them hard to read or hit. If everything gets bigger, nothing gains emphasis.

Widen the window. Resist the urge to open another panel, stretch a paragraph or fill a short list with suggestions. An empty margin can keep the eye on the work. An invisible toolbar that truncates the work is wasting space. The difference is what the space protects.

### Let density follow the activity

Fit many things together when the user needs to compare them. Align the differences. When the user chooses one, let it take the stage. Preserve enough identity and position to make the return effortless.

A photo picker can show a tight grid of 200 candidates. Captioning one deserves a large photograph and a comfortable field. Returning should bring back the same selection and place in the grid. If the job is comparing two crops, keep both visible: the pair is the work.

### Keep the surface quiet and the action close

Put an action on the object it changes. When the status itself can open the choices, prefer that to a separate management toolbar. Give an ordinary action a direct path instead of burying it in an overflow menu to get a cleaner screenshot.

In an inbox, let the subject use the row at rest. Reveal Archive on hover or keyboard focus without moving neighbouring text. Keep the action reachable as focus moves onto it. On touch, offer a visible equivalent; a secret swipe is not enough. If hiding a control makes people hunt for the main action, leave it visible.

### Let complexity recede again

Opening a supporting view usually means switching attention. Replace its peer by default. Allow deliberate comparison when useful. Preserve unfinished input, selection, reading position and a clear way back. A panel must not close if doing so would lose work.

In a writing app, research notes normally replace the chapter outline. Let the writer keep the outline alongside the notes deliberately. Don’t turn that example into a universal panel limit. In a mixing console several channels need to stay visible together.

### Put supporting material later. Keep consequences in sight.

Let people reach the first useful paragraph before the metadata. Scrolling to history is fine. Don’t force a scroll with blank padding or let a fixed bar obscure the next action.

A reader can tuck the full web address into Details while keeping the source visible. A person checking a suspicious link needs the full address first. Similarly, close the filter drawer but leave the active filter visible and removable. A blocked action, failed save or stale result belongs beside the work it affects, even with every optional panel closed.

### Teach through use

When an unfamiliar action becomes useful, show a cue where it can be acted on. Let the cue do the job when the surface allows it. Selecting a transcript passage might reveal a **Loop audio** button with its actual shortcut beside it. Remove the cue when the selection clears. Don’t make everyone read a tour first.

## Transfer the judgment, not the furniture

These examples illustrate trade-offs. They do not prescribe a palette, shape, font, panel count or set of dimensions. On a terminal, giving work room might mean printing the result first and moving a trace behind an explicit detail option. On a monitoring wall, keep simultaneous readings visible and let an abnormal reading stand out. Neither needs to look like a photo editor.

## Check the result

- Widen the view without touching anything. What started competing for attention merely because it fit?
- Try one item, then many. Is a short list allowed to end? Can someone compare the differences that matter without opening every item?
- Use the common action, then leave it. Did a useful control become a hunt? Did the interface accumulate tools? Did the person lose their place?
- Close every optional view. Can someone still tell what has changed, what is acting on the result, and whether it is safe to proceed?

A good critique can recommend keeping a dense screen exactly as it is. Explain what that density lets someone do.
