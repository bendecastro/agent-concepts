# Reader replay brief (proposed; not dispatched)

Run label: replay-reader  
Assigned tasks: replay every reader finding individually.

Start a clean disposable seed-42 profile on the same frozen build and host as the tester, using the lab's verified startup instructions. Do not access live data. Follow the tester's exact actions, within 40 steps total; if a state cannot be reached within the limit, mark it not fully replayed. You may inspect source, accessibility tree and diagnostics after following the steps. Save a screenshot or trace per finding under `run/artifacts/replay-reader/`.

For each finding record observed evidence and exactly one verdict: reproduced; reproduced with differences (describe them); not reproduced; not fully replayed; tool artefact (lab, harness or fixture cause); or misreading. Do not count unplayed findings as confirmed.
