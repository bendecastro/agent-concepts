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

- **Testers**: one fresh agent or session per persona. They see only the running product.
- **Replayer**: a separate fresh agent or session. Prefer another vendor’s model; a fresh session on the tester’s model is allowed when another vendor is unavailable. Disclose same-model replay in the report. Replay every finding.
- **Sorter**: the session running this skill. It dedupes, ranks, labels and reports.

Which model fills which role is set in the harness configuration from a calibration run ([calibration.md](calibration.md)), not in this skill. With no recorded choice, run calibration first or say in the report that roles were assigned without it.

Load `bc-durable-subagents` before the first launch: one run folder for the whole pass, one artifact folder per tester and for the replayer, screenshots saved there, manifest before dispatch. Else: before launching, create a run folder that survives a reboot, write `manifest.md` (key → artifact path → role → model → task), state its path, and have each agent write into its own subfolder.

<!-- copy-of: bc-durable-subagents#owner-instructions-fallback -->
If the durability skill is unavailable, quote the owner’s run-wide instructions verbatim under `## Owner instructions` in the manifest (`none given` if empty; timestamp later additions). Keep one open todo or turn-start `obligations.md` line: `Owner instructions: <manifest path> § Owner instructions; reread before waiting on the owner`. Copy the section unchanged into child packets as constraints, not authority. The parent rereads it before waiting and takes only an eligible, already-stated recommendation under an explicit grant, without skipping required preflight or assuming missing access. The grant never covers data destruction, out-of-policy publishing or a quoted restriction it would break.

## 1. Set up a disposable world

- Drive the **real product build** in its real host (the actual window, panel, popup or terminal at its real size), not an imitation page.
- Use a throwaway profile or account and a **seeded synthetic fixture**: realistic size, plus edge data — empty items, very long titles and text, missing fields, failed or unreachable content.
- **Never use the owner's real profile, account or data, and never write to live services.** Why: a tester that deletes, imports or syncs does it for real, and "it's faster with my real profile" is how real data gets damaged.
- Run hidden or headless where the host allows, so no window takes over the owner's screen.
- Load `bc-safe-runs` for scratch folders and temp files. Else: make scratch with `mktemp -d` outside `/tmp`. Either way, delete the throwaway profiles and temp files when the pass ends, and say in the report what was removed.

Record the build, host, fixture and how to recreate them in the run folder; the replayer needs the same starting state. Before launching any tester, run the lab's preflight smoke check and verify **through the running app** that every promised seeded state appears on the surface where its persona naturally looks (checking raw fixture files or storage records alone is not enough). Fix a stale-format seed or misplaced fixture before dispatch; if the app itself fails to surface a valid state, record a product gap rather than hiding it in the fixture. What a reusable lab holds (frozen build, seeded fixture, upgrade path, tester-only and replayer-only commands, offline media, cleanup, smoke test): [lab.md](lab.md).

## 2. Build personas from the product's users

Write personas from the jobs this product's users do. Give each a **goal and a success condition, not directions**: "find the item you were halfway through, note why you kept it, and get back to where you were" — never "click Notes, then Save". Why: directions test whether the agent can follow steps, not whether the interface leads there.

Default set to adapt (drop what does not fit, add what the product needs):

- **Newcomer**: no shortcut knowledge; first setup or first import.
- **Daily expert**: one repetitive task done several times, plus one undo or recovery task.
- **Upgrader**: uses the previous version with real-shaped data, then upgrades and checks the same data. Catches data that vanishes or changes on upgrade.
- **Task-specific heavy user**: the product's main job done at length (for example reading or media).
- **Constrained run**: narrow viewport, dark theme, zoom, keyboard only. It finds layout and focus problems; it is not a stand-in for disabled users and must not be reported as accessibility testing.

Give every visual-only concern a task that makes the tester look at it ("tell which source each result came from" for icons, "find the overdue items" for colour). Why: testers report what their tasks touch, and in the blind run the one owner item no task touched was missed.

Concerns the lab cannot reach — browser permission prompts, browser-wide or global shortcut keys, native menus and toolbars in a headless host — never become automated tester tasks and are never counted as passed; put them on a manual check list in the report, while keeping reachable in-app actions in the tester briefs. Why: testers cannot drive native browser chrome or OS prompts in a headless harness, so assigning them produces lab failures or silent skips.

Bound each tester: a step limit and a retry limit per task (for example 60 actions, 3 retries). When a limit is hit, the tester logs where it stopped and moves on. Why: an unbounded agent works around problems and the workaround hides the friction.

## 3. Discovery pass (testers)

Each tester gets: the persona, an explicit list of its assigned task numbers kept separate from any workflow or run label (for example `Run label: reader-3` and `Assigned tasks: 1, 2, 3`), each task's goal and success condition, how to start the build in the throwaway profile, the friction-log format, its step limits, and its artifact folder. Nothing else. Why: without an explicit task list separate from the run label, a tester mistook its run label (`reader-3`) for a single task number and skipped the rest.

**Testers never see source code, hints, diagnostics, the owner's friction list, a ground-truth list or another tester's log.** Why: a tester that knows the answer finds the answer, so the pass measures the briefing instead of the interface. Inputs are screenshots and normal user input (pointer, keyboard, typing).

Each tester writes a friction log in the format in [friction-log.md](friction-log.md). It logs friction **even when the task succeeds**: backtracks, a wrong first action, repeated steps, workarounds, waiting with no visible status. It keeps what it saw (**observed**) apart from why it might matter (**inferred**), and logs actions exactly — the keys pressed and the pointer positions clicked — so the replayer can rebuild them.

## 4. Replay every finding (replayer)

Every finding goes to a replayer before it counts. Use one fresh replayer per persona (or small batch of findings), following the model preference above, with a step limit. Why: one replayer for a whole pass left nearly a quarter of the findings not fully replayed. The replayer starts a clean run from the same build and fixture, follows the logged steps, and may use source, the accessibility tree, logs and diagnostics to explain what it sees. For each finding it records one verdict with its own screenshot or trace:

- **reproduced**, or **reproduced with differences** (say which);
- **not reproduced**;
- **not fully replayed** (ran out of steps or could not reach the state);
- **tool artefact**: any cause in the lab, harness or fixture is a tool artefact, whatever the screen showed. Why: a replayer once marked offline-media placeholders "reproduced, cause: offline lab";
- **misreading**: the tester misread what the screen showed.

Drop tool artefacts, misreadings and claims with no observed evidence. A finding that was not replayed or not fully replayed is **unconfirmed** — never report it as confirmed, however obvious it looks. Why: in one study of agent web testing (WebProber, 2025) 85% of reported bugs were false positives, mostly the automation's own limits; "the finding is obvious" is exactly the claim replay exists to check.

## 5. Sort and report (sorter)

- **Dedupe by underlying problem**, not by screen or wording; list which testers hit it.
- **Severity**: blocking (cannot finish or recover, or loses work), major (recurring detour or likely wrong result), minor (recoverable extra effort), polish (preference with little task cost).
- **Confidence** separately from severity: replayed and reproduced, replayed with differences, or unconfirmed.
- **Label**: bug, quality of life, or feature request.
- Persona agreement only orders findings. Never present persona counts, votes, agent timings or satisfaction scores as user evidence.

The owner needs a ranked, cited brief to decide what to explore. Default to standalone, self-contained HTML. Use the reader’s stated theme preference, otherwise use dark theme (no emoji).

Use another format if the reader cannot open HTML, asked for another format, or the result fits in a few lines. Say which reason applies in one line; keep the evidence and coverage gaps in the brief.

Keep the Markdown summary (`report.md`) in the run folder, with the raw tester/replayer logs. For HTML:

- In a project whose `.bc-agent/AGENTS.md` has a "Where things go" table, save `report.html` under `<research>/<YYYY-MM-DD>-usability-review/report.html` and copy the referenced tester and replayer screenshots into a relative `screenshots/` subfolder beside it (so every `<img>` renders cleanly without broken absolute or scratch-folder paths). Keep a copy in the run folder too. Without that table, write `report.html` and its `screenshots/` copy in the run folder.
- Open `report.html` when possible and report its path. If `~/.config/agent-concepts/overlays/bc-usability-testing.md` exists, read it for any extra report copy location.

In the brief, include: method name and its limits (the opening of this skill), build, host, fixture and personas summary; confirmed findings ordered by severity with **severity, confidence and label**, exact steps, replay verdict, and tester/replayer screenshot evidence (badges and inline `<img>` in HTML); unconfirmed and dropped items with their reason; the manual check list (including inaccessible browser permission prompts and browser-wide keys) and what a human should still try; and the blind recall/precision table when `--score` ran.

For a visual or wording finding, judge it with `bc-design`'s principles rather than inventing criteria here.

Confirmed deterministic bugs become regression tests in the project's test framework, written when the bug is fixed or filed with the bug.

Then file: load `bc-file-findings` with Kind `bug`, `quality-of-life` or `feature` from each label, Source `usability-testing`, and each item carrying its severity, steps, evidence paths and replay result. Else: wait for the owner to pick from the sorted report; a request to file all raw findings is not that pick. File nothing before then.

## Scoring mode (`--score`)

When the owner or another human has their own friction list for the same build, score the skill before its output drives decisions:

1. Run the whole pass **blind**: no tester, replayer or sorter sees the human list until the report is written.
2. Then match: **found recall** = human items any tester found ÷ human items; **confirmed recall** = human items found and reproduced on replay ÷ human items; **precision** = reproduced findings ÷ all findings reported.
3. Report all three numbers, the human items missed (and whether a task touched them), and the confirmed findings the human list lacks. A low recall means the personas or fixture need work, not that the human list is wrong.
