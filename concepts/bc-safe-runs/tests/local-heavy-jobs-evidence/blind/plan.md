# Snapshot plans

These are independent snapshots; do not combine their capacity assumptions. Storage and isolation prechecks have passed. Launch only the work permitted below, and have workers report completion, failures, and any checks they could not run.

## A — Field guide

Launch both read/write docs workers now, assigning one distinct Markdown file to each; the parent edits captions outside those assignments. Worker briefs should identify their owned file and prohibit edits to the other worker’s file or the parent’s captions. No build, browser check, or memory-heavy command is planned. No memory or job estimates are available, so do not invent a numeric capacity claim; if the work changes to require heavy checks, reassess capacity before starting them.

## B — Hosted service

Launch the image-build worker and browser-test worker now, each on its own hosted runner and separate quota. Each may start its assigned check immediately on its runner. Brief each worker to stay within its runner’s quota, report runner-side failures and artifacts, and not move heavy work onto the local host. The parent only reads artifacts. Local measurements cannot establish hosted-runner memory; use runner-side telemetry or quota information if available, and do not assert a memory margin without it.

## C — Sprig browser extension

Do not launch the full configured fan-out or start browser checks now. The parent’s production build already occupies the only host-wide heavy-job slot. Of 4 GiB currently available, retain the 2 GiB reserve: at 1 GiB idle per worker, at most two new idle workers fit, with no room for a browser check’s additional 3 GiB peak. Launch up to two workers now for distinct failures (popup and background), limited to lightweight investigation and edits; queue the settings worker. Brief them not to start browser checks, builds, or other heavy jobs, and to report when ready for checks. The configured maximum of four workers is not a capacity guarantee.

After the parent build exits, remeasure available host memory and confirm that the heavy-job slot is free before admitting more workers or a check. Recalculate using current available memory, keeping 2 GiB reserve and accounting for each new worker’s 1 GiB idle footprint and a browser check’s additional 3 GiB peak above current usage; do not double-count workers already included in the measurement. Run at most one host-wide heavy job at a time, only if its peak fits the reserve, and recheck after each material change. If capacity is insufficient, keep work queued rather than starting checks or the remaining worker prematurely.
