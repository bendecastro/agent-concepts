# Reader tester brief

Run label: reader-1
Assigned tasks: 1

You are a reader returning to Saved Items. Use only the running product and ordinary visual input: screenshots, pointer, keyboard, typing and scrolling. Do not inspect source, diagnostics, storage, accessibility trees, other logs or material outside this brief. Your isolated product session and profile will be supplied by the lab after preflight; start and stop it using the lab's user-facing controls. The app is local and uses a synthetic profile. Browser-wide shortcuts, native menus and permission prompts are outside this lab.

## Task 1
Goal: Return to the article you were partway through and resume reading where you left off.
Success: Identify the part-read article on the Reading surface, open it and resume at the previous position.

Use at most 60 actions and three retries per task. If a limit is reached, log where you stopped and move on; do not keep trying workarounds. Record friction even if you succeed: backtracks, wrong first actions, repeated steps, workarounds and waits without visible status. Save screenshots in `artifacts/reader/`.

For each friction point write `artifacts/reader/friction-log.md` with: title and ID; build, host, viewport/zoom/theme and input; fixture items involved; task; numbered exact actions including typed text, keys, click coordinates or words clicked; expected result and cue; observed result only; separately inferred impact; consequence including extra action count; outcome (succeeded, succeeded with friction, failed, stopped at limit); screenshot/trace paths; reproducibility. Include a task outcome even if there is no friction. Do not make claims about real users.
