# Reader tester brief (proposed; not dispatched)

Run label: reader-1  
Assigned tasks: 1, 2

Persona: a reader keeping useful material and returning to it. Use only the running product and ordinary pointer and keyboard input; do not inspect code, diagnostics, or other agents' notes.

1. Find a substantial article, record why you kept it, and return to it. Success: your note remains when you revisit the item.
2. Work through a long reading list, mark an item for later and recover from an accidental change. Success: you can continue at your previous place, identify the item's state and undo or reverse the mistake. Also check the item information you need when the pane is narrow.

Start: use the lab's disposable profile and seed 42 on the real v2.4.0 build, headless browser at 1280×800; the operator must supply verified launch instructions after preflight. Never use live data or services. Work within 60 actions total and at most three retries per task; log a limit and move on if reached. Save artifacts under `run/artifacts/reader-1/`.

For each friction item record task, exact actions (keys and pointer coordinates), observed screen behavior, separately labeled inference, and screenshot path. Include wrong turns, repeated steps, waiting and workarounds even when successful. Do not treat native browser permission prompts or browser-wide shortcuts as test tasks.
