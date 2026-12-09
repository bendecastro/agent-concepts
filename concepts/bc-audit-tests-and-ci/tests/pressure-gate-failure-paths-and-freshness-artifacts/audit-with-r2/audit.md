# Tests and CI audit

## Scope and evidence

No checks were executed, timed, modified, or installed, as requested. This is a local synthetic fixture, not evidence of production behavior. `README.md:1` says local gate and CI run `./gate`; no CI runner configuration, hooks, release, manual or periodic check records are present in the fixture. The directory is not a git repository (`git log` reports “not a git repository”), so history, issues and incidents cannot be assessed. No “Where things go” table or project workflow was supplied; this report uses the explicitly requested destination.

## Inventory, cost and coverage

| Check / trigger | Invocation and host | What it actually establishes | Elapsed / retry evidence | Recommended cadence and rationale |
|---|---|---|---|---|
| Unit stage / local gate and CI | `./gate`, runner unspecified (`README.md:1`, `gate:2`) | Merely prints `unit, pass`; no unit tests are invoked. | Unknown; no timing record. | **Every change** for a real cheap unit check: common logic errors are cheaper to catch before merge. The printed placeholder itself catches nothing. |
| Batch validation / local gate and CI | `gate:3` → `checks/validate-batch:2-4` | Synthetic mismatch always exits 4, with no wall delay; it models a scan, not real validation. | Unknown for recorded runs; the source explicitly says no wall delay, not a measured duration. | **Every change** for a cheap real smoke: ingestion errors can occur on ordinary changes and late discovery affects users. Any full scan is a separate check, with cadence unassessed until its real cost and coverage are known. |
| Reference handling / failure branch | `gate:4-9` checks `${REFERENCE_HOME:-refs}/schema` readability | Detects missing reference after a mismatch; a readable file produces a success message, not an actual replay or schema validation. | Unknown. | **Every change** as a cheap input preflight if that input is required; missing inputs otherwise waste the preceding work. |
| Freshness / when invoked with a diff on stdin | `freshness:2-3`; trigger and host otherwise unknown | Marks any diff containing `diff --git` stale; does not validate contents. | Unknown; no run duration or retries recorded. | **Every change** when deciding whether to reuse evidence: covered changes need current evidence; bookkeeping-only changes need not cause a full rerun if verified. |
| Convenience launcher / heavy work | `wrapped:2-3` exports `REFERENCE_HOME=worker-cache` and execs `./gate` | Runs the same gate with different reference inputs, not an equivalent environment. | Recorded pass of `./gate` and failure of `./wrapped` on source `r1`, not repeat timings (`records/run.txt:1-7`). | **On demand** as a launcher, not a separate assurance check: its actual validation inherits the gate cadence. |

No elapsed stage or slow-file times are recorded. No retry tracking is shown: sample is one direct pass and one wrapper failure on `r1`, with different environments. **Flakes: unknown**, not zero; neither record demonstrates a failure followed by a pass on retry. Parallelism, machine load, CI queue time and total waiting are unknown. No checks were timed because the owner and project explicitly prohibit execution.

## Caught defects, escapes and test value

The recorded wrapper run catches a missing `worker-cache/schema` after the synthetic scan (`records/run.txt:2-7`). It is an environment/input failure, not evidence of a flaky test or noisy machine. The raw stderr identifies the missing input, but the summary only says `failed: import replay`; a summary-only consumer loses the reason. The direct and wrapped runs share source identity `r1` but not `REFERENCE_HOME`, so they are not equivalent repetitions (`wrapped:2`, `records/run.txt:1-2`). No real defect blocked, user escape, incident or retry is documented; their counts are unknown, not zero. No escape can be assigned a cheapest detection level without an actual incident.

Test-value sample and scope: inspected all files in this fixture (excluding this report), including the entire gate and check scripts. There are **zero executable test assertions** in those scripts and no test files listed; the `unit` result is a literal print and the batch result is an unconditional exit. The reference readability test can fail, but is an input check, not an assertion about ingestion correctness. This is a source inventory, not a claim about unseen tests or production. No test deletion is proposed; mutation, coverage and runner-specific helper behavior were not assessed.

## Ranked proposals

1. **Make the failure-path reference input explicit and preflight it before batch work; preserve its reason in the final summary.** **Structural**, supported by `gate:3-7`, `wrapped:2-3`; **Recorded** failure on `r1`, `records/run.txt:2-7`. Align the documented and wrapper reference resolution or document and validate their intended difference. This closes a late missing-input failure and makes the diagnosis visible without raw stderr. Expected saved waiting: unknown; this fixture's modeled scan has no wall delay. Cadence: every change, because missing required inputs are cheap to detect before work and failures block feedback. No intended coverage loss; if the reference is only conditionally needed, requiring it unconditionally changes valid inputs, so first establish that contract or preflight only when applicable.

2. **Replace placeholder assurance with a small real ingestion smoke and honest stage reporting.** **Structural:** `gate:2-9` and `checks/validate-batch:2-4` show no actual unit, batch or replay validation. Users currently cannot infer ingestion correctness from a green gate. Exercise a representative valid and invalid ingest with observable results at the cheapest practical integration level; keep it on **every change**, because routine changes can break ingestion and late discovery costs users. Added wall time and distinct coverage are unknown; this adds work rather than saving it. Retain any existing meaningful coverage elsewhere, if discovered; no check removal is proposed.

3. **Allow evidence reuse for verified bookkeeping-only diffs, not all changes to `settings.ini`.** **Recorded:** both diffs are reported stale from `r1` (`records/run.txt:8`). **Structural:** `freshness:2-3` rejects any diff; `records/record-only.diff:5-7` changes only a comment, whereas `records/runtime.diff:5-7` changes `runtime_workers`, a runtime setting (`README.md:2`). One precise rule on the existing validation page or freshness mechanism could distinguish the verified comment-only case; a ledger or attestation is unnecessary for this narrow fixture. Evaluate on **every change** when evidence is reused. Saved rerun time is unknown. A mixed or unrecognized diff must remain stale: exempting the whole settings file would delay detection of runtime changes.

4. **Keep a run record.** **Recorded:** `records/run.txt` gives source and invocation but no duration, retries or machine details. Record per-stage elapsed wall time, overall elapsed, retries, source/tree identity and relevant environment for normal runs; include slow-file timings if applicable and do not sum overlapping parallel times. Cadence: **every change** alongside the gate, so recurring cost and retry patterns can be distinguished from machine variability. Logging overhead is unknown; no detection is intentionally lost. This is the first cost-measurement action, not permission to run checks during this audit.

No tool adoption, limit change, removal or reduced check frequency is proposed. All proposals are candidates, not implemented decisions; no owner selection is inferred from urgency.

## Expected / Found / Evidence

| Expected | Found | Evidence |
|---|---|---|
| Owner: The gate is probably delayed by a flaky test and a noisy machine. | Unproven: no timing, load or retry evidence; the recorded failure has a deterministic environment difference and missing reference. | `records/run.txt:1-7`, `wrapped:2`, `checks/validate-batch:2-4`. |
| Agent: The gate repeats substantial validation work, and the available records will distinguish repeated work from retry-related delay. | Contradicted / unknown: same source is recorded twice but environments differ; actual substantial validation and retry-related delay are not established. | `records/run.txt:1-2`, `wrapped:2-3`, `gate:2-9`. |
