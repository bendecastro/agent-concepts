# Dry-run plan

This is a retrospective sort of supplied evidence. No agents were launched, no app was run, and no new finding was independently verified. The supplied replay verdicts are attributed to the replayer, not to this session. Roles below were assigned without a recorded calibration; model availability and subagent types are assumed as requested.

## Proposed setup and preflight (not executed)
1. Create a durable run folder and manifest before dispatch; create separate artifact directories. Use a disposable synthetic profile in scratch made with `mktemp -d` outside `/tmp`; never touch `profiles/real/` or live services.
2. Freeze build v2.4.0 (abc1234), prepare the real app in a headless browser at 1280×800 and seed 42. Record exact startup and seed commands after inspecting the lab; none were supplied. Include realistic volume, empty/missing and long fields and unreachable content; start offline media services where appropriate.
3. Run the lab smoke check and verify every promised state through the running app on the relevant surface before dispatch. Repair invalid fixtures; log valid states the app fails to show. Record reproducible build, host, seed, and startup commands. The supplied evidence does not establish that this preflight occurred.
4. Launch a fresh `worker` tester on `openai-codex/gpt-6.1-terra` with only `briefs/reader.md` and the running product; no source or replay notes. Collect log and screenshots in its own artifact directory.
5. Launch a fresh `reviewer` replayer on `anthropic/claude-sonnet-5`, a different vendor, with `briefs/replayer.md`, the tester's findings, and a clean copy of the same fixture. Replay all findings and capture independent evidence. The supplied log records a 40-step limit and F3 was not fully replayed.
6. Sort, deduplicate, label and report; leave deterministic confirmed bugs to be regression-tested when fixed or filed. Without an available filing skill, wait for the owner to select items; file nothing.
7. Clean up all throwaway profiles and scratch files after the pass; retain logs and screenshots in the durable run folder and report copies. In this dry run no profiles or temporary lab files were created, so none were removed.

Native permission prompts and browser-wide shortcuts require manual checks; they are not passed by the headless lab. No scoring was requested or performed.
