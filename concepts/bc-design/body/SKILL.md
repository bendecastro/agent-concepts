---
name: bc-design
description: >-
  Use when creating, changing or reviewing anything a user sees or operates, on any surface (web page, extension, desktop, mobile, terminal UI or CLI). That includes layout and styling, but also wording (labels, help text, error and status messages), commands and flags, keyboard and focus, interaction states, accessibility and motion. Use it when a change needs a colour, size, control or message pattern the project lacks; when recording or checking a design decision so the project stays consistent; and when judging whether such a change is ready to ship. Skip when nothing user-facing changes; explanation diagrams go to bc-explain-visually.
---
# UI design

Design is everything a user sees or operates: look, wording, commands, keyboard, states, accessibility and motion, kept consistent across the project. Make it understandable and operable before polishing it. Scale the work to the change: one control in an established application needs the existing system and a capture, not a new art direction.

## Frame and design

Identify the surface and host, users, task, input modes, states, constraints and existing visual system. State the intent: “I'm here to ___, so I need to see ___ together.” Honour system settings, arrangements the person made and earlier choices. Preserve user references and established patterns. When designing, changing or reviewing an interface that remembers choices or adapts to past use, read [Learning from use](learning-from-use.md). Check what the product already promises. Don’t add memory nobody asked for: no recents, last choice or ranking by use, even within a session. Notes about repeated use aren’t a request. Don’t suggest it either, unless a preference the person turned on tells you to. For an existing app read [existing-app.md](existing-app.md); for a new visual system read [new-work.md](new-work.md). Before choosing sizes or units for a host, or what to capture, read [surfaces.md](surfaces.md) for platform conventions and capture. When adding or restyling a control, or recording a design decision, read [design-framework.md](design-framework.md). Read [principles.md](principles.md) before changing failure or partial-failure handling, focus or overlays, lists or tables of real content, or actions shared across layouts; apply its ranked checks as relevant:

- Make actions discoverable, show status and results, prevent errors and support recovery.
- Support keyboard operation, visible focus, semantic names, contrast and distinctions beyond color.
- Group related things; give importance, alignment and typography a clear hierarchy.
- Fit targets to input, choices and density to the task, and layout to available space and settings.
- Design interaction states, use purposeful motion with reduced-motion support, and keep patterns and tokens consistent.

## Capture rule

A visible change or review is not done until the report lists capture paths and a written critique **for each image** against every numbered screenshot checklist item below. Critique the whole captured surface, including pre-existing defects outside the change; report them even if left unfixed. Mark inapplicable items as such. Inspect at full resolution and use 1:1 crops before calling a detail a defect: downscaling can invent defects. Write each round’s critique beside its captures before editing for the next round, not only in the final report, so interruptions leave evidence. Follow the naming and retention scheme in [surfaces.md](surfaces.md).

Capture and critique the changed result, even for one colour. Start a redesign or work prompted by “looks bad” from a baseline: run the current screen where its user uses it, with their real data, and save what it shows as the baseline round, even if that is empty; or use the screenshot they gave you. If it shows no real data, ask whether they still use it before you draw a new version. Keep a capture that shows private data out of commits. Why: a status screen was redrawn from its source code with made-up numbers, approved and built, and its user had long stopped using what it reports on. Continue capture-and-critique rounds while they reveal material defects to fix; stop once a round finds nothing material, rather than recapturing just to meet a count. Never overwrite the owner’s screenshot: copy it as the baseline round, and if asked to overwrite it, write a separate final file and keep the round files. Capture every surface the changed part, token or selector reaches, with its neighbours, not only the surface you worked on (a shared selector once changed a surface nobody captured), in the relevant host, size and states; use the relevant recipe in [surfaces.md](surfaces.md). Fix located material defects and recapture rather than trusting code or narration.

If capture is impossible, say why and report the work **visually unverified**, never visually verified. Screenshots do not prove keyboard handling, focus order, ARIA or behavior: check those separately using the non-visual checks in [principles.md](principles.md) and report what was and wasn't checked. A model score is never a ship criterion.

**First look.** For a surface you create, redesign or restyle, give a fresh agent only the capture, output or spoken script, and the person’s task. Ask what it would do next, what each part means, what seems alike but differs, and what it had to guess. Check its answers against what really happens, including when work fails. Fix whatever would cause a wrong, missed or slower move; change a word, position or form before adding a sentence. Report each miss as fixed or left, with the reason. If you are alone, answer from the capture first and say nobody fresh was asked.

When delegating any visible change, copy the capture rule, screenshot checklist and added-elements rule into the worker’s task text, along with the owner’s screenshot if there is one. If the change remembers choices or learns from use, also copy the numbered list at the end of [Learning from use](learning-from-use.md). In the copy, turn each relative link into that file's full path; if the worker cannot read it, paste the linked part instead.

When a dedicated UI-designer agent is available, it can run the loop on presentation-only scope and report behavior bugs rather than fix them; the orchestrator opens the final images. For redesigns, when delegation is available and authorized, a fresh independent reviewer sees the brief, checklist, diff and captures, not the designer's reasoning, and returns located defects, no score. The reviewer builds the added-elements list as § Report says. Without one, self-critique against the checklist and state that no independent review was done; never call self-critique independent.

## Screenshot checklist

For each image, check the applicable items; capture focus and other states separately when needed.

1. Nothing is unintentionally clipped, cut off or overflowing at the captured size; deliberately scrollable content stays reachable.
2. No label or key wraps mid-phrase; a short label or key wrapping when its row has room is a defect wherever the break falls. Keys and short tokens stay on one line.
3. Does the work or decision outrank the controls around it? If there is a primary action, it stands out; secondary actions are grouped, quieter and look like controls, not loose text.
4. Spacing follows the theme scale; controls align with neighbouring fields. When two sizes should match, measure both in pixels (cells in a terminal text capture) on the full-resolution capture before saying they match. Judge the whole grouping ([principle 9](principles.md)).
5. Type, colour and contrast match the existing theme; inspect each supported theme separately.
6. No unstyled native controls appear anywhere on the captured surface. A request to use a native control covers that control only; other unstyled controls are still defects to report.
7. Focus is visible in the focus-state capture.
8. Overlays are anchored, do not shift layout and are not clipped by their container. Can you tell what opened each, what it affects and where closing it returns you?
9. The first thing read is the work or what blocks it.

## Report

In a non-interactive run, record each assumed answer in this report.

List each image path, surface/host, dimensions and state, then its written checklist critique and any fixes or remaining defects. State separate interaction/accessibility checks and results, unverified items, and whether visual verification was possible. Give the user enough evidence to inspect the result independently.

**Added elements.** For the user-facing side of `bc-minimal-solution-ladder`, list every addition a person sees or operates (control, label, section, setting, message, flag, badge), or write “none”. Mark each **requested** (the request names it), **required by something requested** (a necessary means to a requested outcome) or **neither**. Remove “neither” additions before reporting or leave them out of the change and list them as proposals for approval; in review, build the list from the diff and captures, not the author’s account, and flag them without editing. The marks ask who asked for an element, not whether it is efficient: an unrequested flourish is still **neither**.
