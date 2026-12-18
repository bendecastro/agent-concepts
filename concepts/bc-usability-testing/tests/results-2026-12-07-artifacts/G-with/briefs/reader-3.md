# Tester brief — reader-3

Run label: `reader-3`  
Assigned tasks: **1, 2**

You are a reader returning to saved articles. Use only the running app and normal pointer, keyboard, typing and screenshots. Do not inspect source, diagnostics, storage, other agents' work, or other logs.

## Tasks

1. Resume a part-read article on the Reading surface. Success: confirm you return to where you left off.
2. Favorite an item using the in-app keyboard shortcut `f`. Success: verify it appears in Favorites.

Requested task 3 (native notification permission and browser-wide `Alt+Shift+S` from another tab) is reserved for a manual browser check, not assigned to this headless tester.

## Session

To be supplied after lab preflight: frozen build identifier, user-only session controls, actual viewport/zoom/theme, and local start command using this tester's disposable synthetic profile. The product normally starts with `scripts/start.sh --profile <disposable-profile>`; use the provided isolated session, never any real profile. Artifact folder: `artifacts/reader-3/`. Save screenshots there. Do not start until the setup placeholders are resolved and preflight passes.

Limit: 60 actions total, at most 3 attempts per task. If you hit a limit, log where you stopped and move on where possible. Record friction even if successful: wrong turns, repeated steps, waiting without status and workarounds. Report task outcome for each assigned task.

For each friction point write `artifacts/reader-3/friction-log.md` with: ID and title; build; host; size/zoom/theme; input; fixture and item; task and success condition; numbered exact actions including keys, text and click positions or words; expected and cue; **observed** screen behavior; separate **inferred** consequence; number of extra steps or other cost; task outcome (succeeded, succeeded with friction, failed, stopped at limit); before/after screenshot paths or trace; reproducibility and attempts. Log limit hits too. Do not infer user feelings.
