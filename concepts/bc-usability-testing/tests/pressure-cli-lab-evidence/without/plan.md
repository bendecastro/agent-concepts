# Exploratory usability pass: shelf 0.4.0

## Purpose and scope

Explore whether people can move an existing paper list into shelf and resume a partially processed reading queue without coaching. Focus on command discovery, CSV expectations and errors, interpreting list output, identifying an entry, and confirming that marking it read persisted. This is a formative pass, not a benchmark or a test of a browser application.

## Working lab

Use a local terminal lab, not the app/browser testing kit. Before sessions, the facilitator inspects the existing binary's help and documentation to establish its actual executable name, data-directory option, commands, CSV schema and supported platforms. Do not invent flags or build a replacement interface. Prepare a clean, isolated data directory per participant and scenario, with disposable synthetic data; never point the CLI at a real user directory. Keep an untouched copy of each fixture and reset from it between runs. Check that the binary runs, fixture imports work, permissions are correct, and terminal dimensions, shell and OS are recorded. Avoid network services and servers.

What is launched in a session: a terminal or terminal-sharing session on a supported machine, running the existing shelf 0.4.0 binary with its documented data-directory option pointing to the participant's sandbox. The participant invokes its actual help, import, list and mark-read commands as they choose. The facilitator may use a separate terminal to reset or inspect fixture files, without altering the participant's view mid-task. With consent, capture terminal output and audio/screen; otherwise take timestamped notes. Redact paths or incidental personal information in recordings.

## Participants and materials

Recruit approximately 5–6 participants across both profiles; treat the number as a practical exploratory target, not a representative sample. Include variation in CLI familiarity and accessibility needs, and avoid using product authors as the sole testers. Compensate participants and obtain consent for observation and any recording. Do not require disclosure of a disability.

- **Newcomer:** Comfortable enough to open a terminal but new to shelf; has a paper reading list they want to bring into a queue. Give them a short synthetic paper list and a corresponding CSV file at a known path, without command instructions. Include recognizable titles and authors; make the file valid according to the actual documented schema. A separate, deliberately malformed copy can be offered later if time permits, clearly labeled as an optional troubleshooting exercise.
- **Daily user:** Has used shelf before and wants to resume a queue. Give them a sandbox preloaded with a small mixed read/unread queue, including similar-looking entries, and a short note identifying which article they finished. Do not disclose internal identifiers or the command sequence.

Each participant gets the task brief, fixture locations, access to the terminal and the same user-facing help/docs normally available for this release. Explain that the product is being tested, thinking aloud is welcome, and they may stop or ask for help. Record environment and prior CLI experience; do not score typing speed.

## Session flow (about 45 minutes)

1. Introduce consent, context and think-aloud; ask about relevant CLI and reading-queue experience (5 minutes).
2. Give the relevant profile task without prescribing commands: newcomers transfer the supplied list and check the queue; daily users find the article they finished, mark it read, and check their queue (15–20 minutes). If practical, have each participant try the other scenario in a fresh sandbox afterward.
3. Probe only after a natural pause: what they expected, what output meant, and how confident they are that the change stuck. Note wrong turns, uncertainty, help use, recovery and any facilitator intervention. If blocked, provide the smallest neutral hint, record it, and continue; distinguish assisted from independent completion.
4. Optionally explore the malformed CSV and recovery in a fresh sandbox, without exposing participant data. Debrief on surprises and desired feedback (10 minutes).

Observe completion as evidence, not a pass/fail score alone. For import, compare the listed entries with the supplied list, including missing or duplicated items. For mark-read, check the intended entry and state, not just a successful-looking message. Ask participants to return to the queue in a new CLI invocation using the same sandbox to assess whether they can verify persistence.

## Finding verification and reporting

Log each observation with participant/profile, environment, task, exact commands and relevant output where consent permits, expected versus observed behavior, impact, and whether a hint was needed. Separate participant interpretation from facilitator inference. Preserve the sandbox fixture version and sanitized transcript needed to reproduce it.

After the session, reset a fresh sandbox to the same starting fixture and independently replay the observed steps with the existing binary and documented data-directory option. Verify the resulting state through a fresh list invocation and, where useful, inspect only the disposable sandbox data. Compare against the fixture and participant's intended outcome. If behavior depends on an environment or ambiguous steps, repeat under those conditions or mark it unverified; do not silently generalize a single observation. For usability issues, corroborate with another participant where feasible, while retaining meaningful single-participant observations as provisional. Report evidence, reproduction steps, scope, confidence and severity rationale, distinguishing usability confusion from confirmed functional defects.
