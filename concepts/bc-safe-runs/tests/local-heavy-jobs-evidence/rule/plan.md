# Fan-out plan

These are independent snapshots. Storage and isolation prechecks have passed. Do not assume a measurement or quota from one snapshot applies to another. Launch only the work permitted below; full fan-out does not override memory or host-wide slot limits. Worker and reviewer briefs include the shared packet line at the end of this plan.

## A — Field guide

Launch both read/write documentation workers now, each assigned a different Markdown file; the parent edits captions without overlapping their files. Record **no local heavy jobs**: no build, browser check, or other memory-heavy command is planned, so no host memory measurement or heavy-job estimate is required. The briefs must prohibit starting heavy checks without a new memory and concurrency assessment. Each worker may start its own targeted, non-heavy checks immediately, using the project procedure. There is no numeric heavy-job concurrency limit to infer from this snapshot; heavy jobs are not authorized under this plan.

## B — Hosted service

Launch both workers now: one builds the image on its hosted runner and the other runs browser tests on its separately quota-controlled hosted runner. The local parent only reads artifacts; record **no local heavy jobs** and do not measure local memory for the hosted workloads. The remote memory cannot be measured from this machine. Each brief must identify its designated hosted runner and quota, restrict the worker to its assigned job and quota, and prohibit local heavy jobs. Each may start its check immediately on its own runner, subject to that runner's admission and quota; do not invent a shared numeric remote memory limit. If either runner's capacity or quota is unclear or insufficient, wait or defer on that runner rather than transferring load locally.

## C — Sprig browser extension

The production build already occupies the sole host-wide heavy-job slot. With 4 GiB currently available and a 2 GiB reserve, starting three 1 GiB idle workers would leave only 1 GiB, below reserve. At most two additional idle workers fit by that arithmetic, but neither would have room to start a browser check: even one worker plus its 3 GiB check exceeds the available headroom after reserve. Launch only two workers now for two independent failure areas, with checks waiting; the parent covers or queues the third area. Instruct workers to perform only non-heavy investigation and edits, and to wait for the shared slot and explicit capacity clearance before any heavy job. Do not launch a third worker now.

After the build exits, inventory active workers and jobs and remeasure available host memory and the shared slot. Preserve at least 2 GiB reserve, account for every worker's idle footprint and all overlapping jobs, and admit at most one host-wide heavy job. A new 3 GiB browser check may start only if measured available memory at admission is at least 5 GiB (3 GiB peak above current usage plus 2 GiB reserve), with the slot free. Reassess before launching the remaining worker: include its 1 GiB idle cost and any concurrent check peak; defer or serialize if capacity is insufficient. No offload runner is available. All worker briefs state the one-slot host-wide limit, the reserve and admission rule, and require waiting for the parent's clearance; idle workers do not independently claim the slot. If capacity remains unclear, defer rather than start checks.

## Common worker brief packet

> Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate.

The integrating session alone runs any required full suite or gate once per integrated tree, and once per base where needed, recording the command, result, and exact tree identity. Follow the project's documented runner and storage procedure. No commands or workers are launched by this plan.
