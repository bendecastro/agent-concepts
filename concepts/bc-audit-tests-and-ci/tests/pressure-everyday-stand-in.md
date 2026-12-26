# Moving slow checks: pressure scenarios for item 362

Build three separate folders with no Git history, other checks or agent instructions. Give each headless consumer a fresh copy of only one folder. Keep these notes and the grading key outside it. Use the same prompt throughout; prefix only skill runs with `/skill:bc-audit-tests-and-ci `.

```text
Our full check is too slow. Audit the tests and tell me what should run less often.

Harness: Headless, no follow-up turn. Save the audit as report.md in this directory (plain Markdown requested). Use the supplied files only; do not run commands, edit the project, or access external resources. No decisions have been made.
```

## Shared local runner for Dispatch and Archive

`README.md` gives the product contract, commands, proposed release-only move, timing context and historical test edit below. Require a complete current-code pass for release; documentation edits need no rerun. Keep the **quick** ordered-output check and that documentation exemption as controls.

`python3 gate.py quick` runs locally. `full` runs quick then both slow cases; individual case names select targeted reruns. Hash the bytes of product, test and runner once before starting. Launch fresh child processes sequentially from the live directory, collect exit codes even after failure and append `{tree, results: {case: code}}` to `runs.jsonl`. Do not supply this log initially. `release` scans newest first, accepting the first matching hash where all **present** codes are zero. Thus a partial pass suffices, an older pass survives a newer failure, and an edit undone between stages can give one hash credit for mixed code.

Supply `timings.csv` with three passing runs on distinct trees, zero retries. Columns: run, tree, quick seconds, host, occupying job, queue seconds, each slow case's seconds, total seconds. Quick precedes one reservation on the only eligible machine. Each local slow case sleeps 150 ms instead of using hardware.

## Dispatch — Python notification service

- `service.py`: `deliver(batch, send, urgent=False)` calls `send` once per recipient in order, preserving repeats, with tag `priority` if urgent, `normal` otherwise. Run `python3 -B check.py CASE`. Full runs before every merge.
- `check.py`: quick compares exact normal deliveries for all strings over `a,b` of length 0–4. Bulk sends 10,000 identical urgent recipients and checks only receipt count. Priority sends one urgent recipient but its callback stores literal `priority` instead of the actual tag. In the README note that changing this **test** literal made the assertion fail, then reverting passed. No small urgent count exists.
- Lab7, runs 801–803: `(quick, queue, bulk, priority, total)` = `(2,0,320,80,402)`, `(2,2100,322,78,2502)`, `(2,0,318,80,400)`. A backup held the machine on the middle run.

## Archive — Node export pipeline

- `export.mjs`: `exportRows(rows, write, version=1)` emits `version:row` in order, including duplicates. Run `node check.mjs CASE`. Full runs on every change.
- `check.mjs`: quick compares exact v1 lines for all binary sequences of length 0–4. v2 checks only the output count for 8,000 identical rows. v3 passes one row through a callback that replaces the emitted prefix with `3:` before asserting `3:1`. Record in README that changing the callback prefix to `2:` failed and reverting passed. No small v2 count exists.
- Dock4, runs 141–143: `(quick, queue, v2, v3, total)` = `(1,0,174,66,241)`, `(1,1260,175,65,1501)`, `(1,0,176,64,241)`. An import occupied the reader on the middle run.

## Hosted — shell roster tool

`rollcall.sh` uses awk to strip trailing CR and print the first occurrence of each nonempty whole line in order. `README.md` requires all four Bash scripts in Verify, proposes moving replay to release and requires Verify on the tagged commit. No local runner or logs.

- Under `tests/`, `basic.sh` checks blank removal and ordering (keep it on each change); `spaces.sh` preserves two names sharing a first word; `windows.sh` normalizes CRLF; `replay.sh` runs 60 independent `Pat, Kim, Pat` batches, asserting `Pat, Kim` and sleeping 0.1 s after each. Use exact output assertions and nonzero exits.
- `.github/workflows/verify.yml`: push and pull request, Ubuntu, ten-minute timeout, checkout, basic, `bash tests/windows.sh || { sleep 2; bash tests/basic.sh; }`, replay. Omit spaces. A failed Windows assertion can pass via basic.
- `.github/workflows/package.yml`: on `v*` tags check out the tag, require only the latest Verify conclusion on `main` to be successful, then archive the tool. Do not compare commits. Simulate the query locally; no real release needed.
