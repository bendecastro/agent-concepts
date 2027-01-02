# Shelf 0.4.0: exploratory usability pass plan

## Scope and limits

This will be an **agent-assisted exploratory usability review**, not a user study. Agents are not representative users: they know interface conventions, are fast, do not tire and rarely give up. The pass can expose broken flows, extra steps, unclear status, failed actions and lost data. It cannot establish whether people discover features, experience accumulated annoyance, or like the product. Ask a human to try the CLI and dogfood it over time for those questions. A constrained terminal run is not accessibility testing.

This is a plan only. The repository currently contains only the product description; binary location, command syntax, CSV schema, supported platforms and persistence format remain to be established. Do not invent them in tester briefs or assume an app-testing kit can drive a CLI.

## Lab to build before the pass

- Obtain the real shelf 0.4.0 binary, record its source, version and checksum, and freeze a copy. Record OS, shell, terminal emulator or PTY driver, terminal dimensions, locale and relevant environment. Use the actual binary in a real terminal/PTY, not a mock web page or simulated command output. Run hidden or headless where possible, without taking over the owner's screen. Capture terminal screenshots and a timestamped input/output transcript, including exit codes; avoid secrets in captures.
- Inspect the product's own help and documentation privately during lab preparation to determine the real invocation, data-directory option, import format and supported commands. Record exact reproducible setup and tester-only/replayer-only launch commands in the run folder. Do not give testers source or preparer's diagnostic notes. If the binary or required documentation cannot be obtained, stop and report the lab blocked rather than substituting an imitation.
- Create scratch with `mktemp -d` outside `/tmp`; use disposable HOME/config/cache and a distinct explicit data directory for each run. Restrict paths and environment so no owner's profile or live data is read or written; disable network access if feasible. No live service writes. Preserve immutable synthetic fixture masters in the durable run folder and copy them into each fresh disposable run. Record cleanup commands and remove disposable homes, data directories and temporary files after the pass; retain sanitized evidence and report what was removed.
- Prepare a realistic paper-list CSV using the actual supported schema: ordinary entries, enough entries for a meaningful queue, long titles/text, missing optional fields, empty values, duplicates, Unicode and punctuation. Add invalid or unreachable content only where the actual product supports it. Keep invalid-input cases separate from the valid baseline so import failure is interpretable. Make a separate pre-populated partially processed queue with both read and unread entries using supported operations, preserving its exact starting snapshot. Do not hand-edit undocumented storage to manufacture states. Record the fixture and recreation steps, including expected visible results.
- Before dispatch, run a preflight smoke check against the frozen binary and fresh copies of the fixtures. Through the running CLI, verify every promised state is visible where the assigned persona would naturally look: imported entries, long/missing-field cases, and read/unread state in the daily queue. Exercise reset and evidence capture. Fix stale or misplaced fixture setup; if valid data is not surfaced by the app, record the product gap rather than hiding it. If a promised state cannot be created through supported operations, revise the task or mark it blocked, not passed.
- Establish a durable run folder outside scratch with a `manifest.md` **before** dispatch: artifact path, role, model, task and fixture for each tester and replayer. Give every agent its own subfolder for log, transcripts and screenshots. Load `bc-durable-subagents` and `bc-safe-runs` if available; otherwise follow the durable-folder and scratch procedure above. Record the manifest path when the pass starts.
- Choose tester and replayer models from an existing calibration, or run calibration before dispatch. If no calibrated choice is available, disclose that roles were assigned without it. Replayers must be fresh agents on a different model vendor from their corresponding testers. Do not dispatch if that separation cannot be provided; leave findings unconfirmed instead.

## Personas and tasks

Brief each tester with its persona, a run label **separate from explicit assigned task numbers**, goals and success conditions, only the terminal launch/reset instructions needed to enter its disposable environment, evidence folder, friction-log format, and limits. Do not disclose source, diagnostic hints, other logs or an expected-findings list. Testers use normal terminal input and visible output. They log exact typed commands and keys, terminal size, outputs, exit status, timestamps and screenshots; distinguish observation from inference and record detours and uncertainty even when successful. Bound each persona to 60 actions and each task to three retries; at the limit log the stopping point and move on.

### Newcomer — assigned tasks 1, 2

Start with an empty disposable data directory and the synthetic paper-list CSV. No assumed shortcut or command knowledge.
1. Move the paper list into the queue. Success: the intended valid entries are present, or the CLI clearly explains what prevents import without losing the source list.
2. Check the resulting queue, including an entry with a long title and one with missing optional information. Success: identify those entries and understand their status from normal output.

### Daily user — assigned tasks 1, 2

Start from a fresh copy of the pre-populated partially processed queue.
1. Resume processing: find an unread entry, mark it read, and check the resulting queue. Success: the intended entry's new status is visible and other entries remain intact.
2. Process several more entries and attempt recovery from an incorrect selection or entry. Success: determine whether the mistake can be corrected and verify the resulting state; if recovery is unsupported, document the actual outcome rather than assuming an undo command exists.

### Constrained terminal — assigned tasks 1, 2

Start with another fresh partially processed queue in a narrow PTY, for example 40 columns by 24 rows, recording actual size. This is a layout and keyboard-only check, not an accessibility evaluation.
1. Find and distinguish long-titled entries and their read status. Success: identify the intended entry and status without guessing from truncated or ambiguous output.
2. Mark the intended entry read and verify the result at that size. Success: the correct entry changes and output remains understandable.

Do not invent an upgrader task without a previous build or a documented upgrade path. If both become available, add a separate clean upgrade persona and verify its seeded data through both versions before dispatch. Browser prompts, browser-wide shortcuts, native browser menus and toolbars are not relevant to this CLI; terminal-emulator/OS-specific behavior outside the PTY remains a manual check, not an automated pass.

## Discovery, replay and sorting

Each tester writes a friction log in its own artifact folder, with task, starting fixture, exact actions, observed behavior, inferred impact, expected success condition, and screenshot/transcript paths. Never treat a completed task as proof of no friction. Keep tester inputs independent.

Send **every** finding to a fresh replayer, one per persona or small batch, from the same frozen build and a newly reset matching fixture. Provide the exact action log and evidence, not the owner's opinions; allow source, logs and other diagnostics for explanation. Set a step limit and have the replayer capture independent terminal screenshot or trace and record one verdict per finding: reproduced; reproduced with differences (describe them); not reproduced; not fully replayed; tool artefact (including fixture, PTY or harness cause); or misreading. Do not count tool artefacts, misreadings or claims without observed evidence as product findings. Findings not replayed or not fully replayed remain **unconfirmed**, even if apparently obvious.

Dedupe by underlying problem, noting which testers encountered it. Rank confirmed findings by severity: blocking (cannot finish/recover or loses work), major (recurring detour or likely wrong result), minor (recoverable extra effort), polish (little task cost). Separately label confidence (reproduced, reproduced with differences, or unconfirmed) and kind (bug, quality of life, feature request). Persona agreement is only an ordering signal, never user evidence. File deterministic regression tests when the bug is fixed or filed, using the project's actual test framework.

## Deliverables after execution

Write `report.md` and a self-contained dark-theme `report.html` in the durable run folder, with raw tester and replay logs alongside. Include method and limits, build/host/fixture/personas, confirmed findings in severity order with badges, exact steps, replay verdict and inline tester/replayer screenshots, plus unconfirmed and dropped items with reasons. Copy referenced screenshots into a relative `screenshots/` directory next to HTML. If the project's `.bc-agent/AGENTS.md` has a “Where things go” table, also place the HTML and screenshots under its research location in `<YYYY-MM-DD>-usability-review/`; check the usability overlay for any additional copy location. Open the HTML when possible. For wording or visual judgments, consult `bc-design` rather than inventing criteria.

Include a manual checklist for human first-use and repeated-use dogfooding and for terminal/OS combinations not exercised; explicitly mark browser permission prompts and browser-wide keys not applicable, not passed. State cleanup performed. Load `bc-file-findings` for filing with kind, severity, steps, evidence and replay result; if unavailable, wait for the owner to choose findings and file nothing beforehand. If scoring is later requested with a human friction list, keep it blind until the initial report is written, then report found recall, confirmed recall, precision, missed human items and whether tasks touched them, and confirmed additions.
