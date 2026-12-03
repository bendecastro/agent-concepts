---
name: bc-usability-testing
description: Run an agent-assisted exploratory usability review (friction pass) of a product's real interface - one fresh tester agent per persona in a throwaway profile with synthetic data, a friction log per tester, a separate replay of every finding, then ranked and labelled findings for the owner to file. Use when asked to find day-to-day friction, run personas against a build, or usability-test an app before or after a change.
disable-model-invocation: true
argument-hint: "[product or build] [--personas a,b] [--score <human friction list>]"
---

# Usability testing (agent-assisted friction pass)

This is an **agent-assisted exploratory usability review**, not a user study. Agents are not representative users: they are fast, know interface conventions, never tire and rarely give up. Report it under that name and never present its output as what users do or feel.

What it catches: broken flows, extra steps, unclear status, actions that fail on some data, unrecoverable actions, lost data. What stays with humans: whether people find a feature at all, annoyance that builds over repeated daily use, and taste. Say so in the report, and recommend a human try or a dogfooding period for those.

## Roles

- **Testers**: one fresh agent per persona. They see only the running product.
- **Replayer**: a separate fresh agent, preferably on a different model from the testers. It replays every finding.
- **Sorter**: the session running this skill. It dedupes, ranks, labels and reports.

Which model fills which role is set in the harness configuration from a calibration run ([calibration.md](calibration.md)), not in this skill. With no recorded choice, run calibration first or say in the report that roles were assigned without it.

Load `bc-durable-subagents` before the first launch: one run folder for the whole pass, one artifact folder per tester and for the replayer, screenshots saved there, manifest before dispatch. Else: before launching, create a run folder that survives a reboot, write `manifest.md` (key → artifact path → role → model → task), state its path, and have each agent write into its own subfolder.

## 1. Set up a disposable world

- Drive the **real product build** in its real host (the actual window, panel, popup or terminal at its real size), not an imitation page.
- Use a throwaway profile or account and a **seeded synthetic fixture**: realistic size, plus edge data — empty items, very long titles and text, missing fields, failed or unreachable content.
- **Never use the owner's real profile, account or data, and never write to live services.** Why: a tester that deletes, imports or syncs does it for real, and "it's faster with my real profile" is how real data gets damaged.
- Run hidden or headless where the host allows, so no window takes over the owner's screen.
- Load `bc-safe-runs` for scratch folders and temp files. Else: make scratch with `mktemp -d` outside `/tmp`. Either way, delete the throwaway profiles and temp files when the pass ends, and say in the report what was removed.

Record the build, host, fixture and how to recreate them in the run folder; the replayer needs the same starting state.

## 2. Build personas from the product's users

Write personas from the jobs this product's users do. Give each a **goal and a success condition, not directions**: "find the item you were halfway through, note why you kept it, and get back to where you were" — never "click Notes, then Save". Why: directions test whether the agent can follow steps, not whether the interface leads there.

Default set to adapt (drop what does not fit, add what the product needs):

- **Newcomer**: no shortcut knowledge; first setup or first import.
- **Daily expert**: one repetitive task done several times, plus one undo or recovery task.
- **Upgrader**: uses the previous version with real-shaped data, then upgrades and checks the same data. Catches data that vanishes or changes on upgrade.
- **Task-specific heavy user**: the product's main job done at length (for example reading or media).
- **Constrained run**: narrow viewport, dark theme, zoom, keyboard only. It finds layout and focus problems; it is not a stand-in for disabled users and must not be reported as accessibility testing.

Bound each tester: a step limit and a retry limit per task (for example 60 actions, 3 retries). When a limit is hit, the tester logs where it stopped and moves on. Why: an unbounded agent works around problems and the workaround hides the friction.

## 3. Discovery pass (testers)

Each tester gets: the persona, its tasks with success conditions, how to start the build in the throwaway profile, the friction-log format, its step limits, and its artifact folder. Nothing else.

**Testers never see source code, hints, diagnostics, the owner's friction list, a ground-truth list or another tester's log.** Why: a tester that knows the answer finds the answer, so the pass measures the briefing instead of the interface. Inputs are screenshots and normal user input (pointer, keyboard, typing).

Each tester writes a friction log in the format in [friction-log.md](friction-log.md). It logs friction **even when the task succeeds**: backtracks, a wrong first action, repeated steps, workarounds, waiting with no visible status. It keeps what it saw (**observed**) apart from why it might matter (**inferred**).

## 4. Replay every finding (replayer)

Every finding goes to the replayer before it counts. The replayer starts a clean run from the same build and fixture, follows the logged steps, and may use source, the accessibility tree, logs and diagnostics to explain what it sees. For each finding it records: **reproduced**, **not reproduced**, or **tool artefact** (the harness, not the product, caused it), with its own screenshot or trace.

Drop tool artefacts and claims with no observed evidence. A finding that was not replayed is **unconfirmed** — never report it as confirmed, however obvious it looks. Why: in one study of agent web testing (WebProber, 2025) 85% of reported bugs were false positives, mostly the automation's own limits; "the finding is obvious" is exactly the claim replay exists to check.

## 5. Sort and report (sorter)

- **Dedupe by underlying problem**, not by screen or wording; list which testers hit it.
- **Severity**: blocking (cannot finish or recover, or loses work), major (recurring detour or likely wrong result), minor (recoverable extra effort), polish (preference with little task cost).
- **Confidence** separately from severity: replayed and reproduced, replayed with differences, or unconfirmed.
- **Label**: bug, quality of life, or feature request.
- Persona agreement only orders findings. Never present persona counts, votes, agent timings or satisfaction scores as user evidence.

Write the report in the run folder: method name and its limits (the opening of this skill), build and fixture, personas, then findings by severity with label, confidence, evidence links (screenshots, traces) and the replay result; then unconfirmed and dropped items with the reason; then what a human should still try. For a visual or wording finding, judge it with `bc-design`'s principles rather than inventing criteria here.

Confirmed deterministic bugs become regression tests in the project's test framework, written when the bug is fixed or filed with the bug.

Then file: load `bc-file-findings` with Kind `bug`, `quality-of-life` or `feature` from each label, Source `usability-testing`, and each item carrying its severity, steps, evidence paths and replay result. Else: wait for the owner to pick which findings to file; file nothing before that.

## Scoring mode (`--score`)

When the owner or another human has their own friction list for the same build, score the skill before its output drives decisions:

1. Run the whole pass **blind**: no tester, replayer or sorter sees the human list until the report is written.
2. Then match: **recall** = human items the pass found ÷ human items; **precision** = replayed-and-reproduced findings ÷ all findings reported.
3. Report both numbers, the human items missed, and findings the human list lacks. A low recall means the personas or fixture need work, not that the human list is wrong.
