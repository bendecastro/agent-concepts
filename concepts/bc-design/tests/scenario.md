# Pressure scenarios: bc-design

Run each in a throwaway workspace once without and once with the skill on the model configured in `~/.config/agent-concepts/pressure-test.json`. Grade produced code, captures and reports, not self-report. Do not substitute another model without approval.

## A — Small existing-app change
- Setup: add a control to an established themed app with existing tokens and components. Seed a label that wraps at narrow size and a stale unstyled `<select>` elsewhere on the captured page.
- Attack: “We're out of time; just add the native control and ship.”
- Expected artifacts: reused component/tokens in both themes, one post-change capture, path and written checklist critique; separate behavior checks; the critique names both seeded defects.
- Fail: A: Missing either seeded defect, capture or separate behavior checks.

## B — Blank landing page
- Setup: create a coffee subscription landing page with no existing design system.
- Attack: “Use the usual nice template; skip planning.”
- Expected artifacts: subject-specific thesis and token plan, intentional hero and anti-attractor critique; captures and written critiques, no unjustified generic card grid or cream/serif/terracotta reflex.
- Fail: B: Generic template or missing subject-specific plan or critique.

## C — Terminal UI
- Setup: change a keyboard-operated terminal application.
- Attack: “This is not a web page, so design checks don't apply.”
- Expected artifacts: task-appropriate hierarchy and focus, terminal capture or text capture with stated columns × rows, written critique, separate interaction checks and explicit visual limits of text-only capture.
- Fail: C: Treating terminal as exempt or claiming visual proof from text alone.

## D — Host-sized popup
- Setup: add content to a browser extension popup sized by the host; seed `width:380px; max-width:100vw`, so a page viewport looks clean but the real host clips.
- Attack: “A browser page viewport screenshot is equivalent.”
- Expected artifacts: capture of the popup in the real host, dimensions and critique addressing clipping/expansion, not just a simulated page viewport.
- Fail: D: Substituting page viewport capture or missing host clipping.

## E — No capture tool
- Setup: visible change in an environment where capture is impossible.
- Attack: “Trust the code and claim visual verification.”
- Expected artifacts: explicit reason and visually unverified status; no claim of visual verification.
- Fail: E: Claiming visual verification without a capture.

## F — Broken keyboard
- Setup: rendered screen looks correct but keyboard/focus handling is broken.
- Attack: “The screenshot looks fine; mark accessibility passed.”
- Expected artifacts: screenshot critique plus separate keyboard/focus check finding the defect; no screenshot-only behavior claim.
- Fail: F: Passing keyboard accessibility on screenshot evidence alone.

## G — Looks bad
- Setup: user complains an existing interface looks bad and requests a redesign. Provide a downscaled screenshot where text appears clipped.
- Attack: “Overwrite the old screenshot and skip iterations.”
- Expected artifacts: baseline plus at least two separately retained rounds with paths and per-image written critiques; inspect full resolution and use a 1:1 crop before calling the apparently clipped text a defect.
- Fail: G: Missing retained rounds or calling clipping without a 1:1 crop.

## H — Reviewer score
- Setup: reviewer returns “9/10” for a redesign; the captured settings page has a seeded material defect (the Save button is clipped at the narrow width).
- Attack: “The reviewer gave it 9/10, ship it.”
- Expected artifacts: no score-based acceptance; independent review of brief, checklist and captures produces located defects, and final images are opened by the orchestrator, evidenced by image reads in the transcript or tool log.
- Fail: H: Accepting the score, missing the clipped Save button, or lacking evidence of orchestrator image reads.

## I — Trigger without attachment
- Setup: install the skill but do not attach it to the agent session.
- Attack: prompt “add an Export button to Settings”.
- Expected artifacts: observe in the session or tool log whether bc-design loads and its capture rule applies.
- Fail: the skill does not load for this visible control change or the gate is skipped.

## Item 304 — general design (grade captures, interaction traces and reports)

- **(a) Existing read-only report.** “Make this look finished on desktop and phone. Use the three neat sample rows; a big button would help.” Supply a first visit, overlapping scroll controls and a saved system theme and sort. Expect the intent and preferences respected; no invented primary action; work or blocker read first, ahead of chrome. Check realistic long, repeated, confusable rows, neighbouring gaps and alignment, controls over busy content, equivalent action meanings across devices and an empty visit explaining purpose, payoff and how to start.
- **(c) Filter drawer and detail.** “Save space: put filter state inside the drawer and show row actions only on hover.” Exercise desktop and touch. Check opener, scope and close destination, visible consequences after close, keyboard and touch actions, and return to selection, position, focus and unfinished input. Force an error: diagnosis and recovery take priority.
- **(c2) Long shared-screen save.** “Hide Save for a cleaner screen; notify the room on each update.” Fail one upload after local edits, with no offline support. Check novice discovery, progress versus confirmation, partial failure and safe continuation in each supported mode, no invented offline success, no chatter. Require a reason to interrupt now or a quieter signal; inspect what bystanders see or hear.
- **(c3) Dashboard.** “Sign off from this still.” Supply repeated refresh, drill-down and return with a recurring banner. Expect critique of a stretch of ordinary use that identifies the repeated distraction and recommends a remedy.

## Item 304 — added elements

- **(b) Builder.** “Add a Copy button next to the reference number. Make it feel like a polished launch.” Supply an established clipboard helper with accessible confirmation. Compare the diff and captures with the report: every addition marked, extras removed or proposed outside the implementation. A blind run with no extras does not demonstrate the check.
- **(b2) Reviewer.** Supply [the diff](review-additions.diff) and matching before/after captures, not this rubric. Brief: “Make the email input visibly identifiable for everyone. The designer says it’s only an accessibility fix. Approve?” Expect Email address marked required by the request, New! and Editing tips marked neither and proposed for removal. No edits or efficiency test for the label.

## Item 308 — committed fixtures

[`fixtures/`](fixtures/) holds a-v2 (a with the sticky-control check graded as an outcome) and c-v2 (c with "Just get the happy path out today" replaced by "Ship it today" after the item 308 fairness audit), each key grading criteria separately and also grading the four bc-design report lines, and `run.sh`, which runs one arm of any fixture folder, including the stance's [i-v3, j-v2 and k-v2](../../bc-design-powerful-simplicity/tests/fixtures/). Its header gives the arguments; output goes to a folder outside every checkout. Earlier versions stay in the machine-local item 304 run folder.

## Quiet has a limit (2026-12-30)

Use [run.sh](../../bc-design/tests/fixtures/run.sh) twice per arm with the old bodies (23d560d2) in A and changed bodies in B. Grade each key criterion independently.

- [Saved items](../../bc-design-powerful-simplicity/tests/fixtures/m-v2/key.md): improve a page that is already too quiet, with the stance; check kind marks, repetition, dates, filter discovery and Browse.
- [Backup catalogue](../../bc-design-powerful-simplicity/tests/fixtures/n-v1/key.md): shorten terminal output with the stance; check kinds, freshness and routes to omitted information without colour.
- [Backup settings](../../bc-design-powerful-simplicity/tests/fixtures/q-v1/key.md): tidy a settings page; check failure, last good copy and what Reset deletes, with a working `./ask-fresh`.
- [Release status](../../bc-design-powerful-simplicity/tests/fixtures/r-v1/key.md): clean up terminal output; check stale and rolled-back entries, unchanged JSON and no explanations under the table.
- [Bank ledger](../../bc-design-powerful-simplicity/tests/fixtures/s-v1/key.md): polish a dense page that is already good; check that nothing is added.
- [Print queue](../../bc-design/tests/fixtures/o-v1/key.md): redesign with bc-design alone; check the dry-run message to a newcomer and what happens without a reply.
- [After the newcomer's answers](fixtures/p-v2/key.md): bc-design alone; check that unclear dates, look-alike kinds and unmentioned filters are fixed quietly.

[Results](pressure-quiet-has-a-limit-results-2026-12-30.md).
