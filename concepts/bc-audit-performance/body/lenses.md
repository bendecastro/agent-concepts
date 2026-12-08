# Patterns by project type

Read only the sections matching this project. The entry skill's general
categories are the coverage checklist; these patterns help choose what to
look for, not what to assume is slow.

## Local-data interactive app

1. **Cold paths and entry waterfalls** — every user-facing entry point (main app, popups, panels, CLI commands, worker wake-ups): sequential awaits before first paint, duplicate reads of the same store or tree, eager builds of search indexes or closed views.
2. **Algorithmic scaling (`O(N^2)` / `O(K x N)`)** — nested linear scans over trees or collections, unindexed lookups inside loops, repeated parsing or URL/text normalization across the same rows, unmemoized derived flattenings.
3. **Persistence and I/O amplification** — per-item database transactions or full-blob checkpoint rewrites inside bulk loops, full-table scans where a state/key index belongs, storage dumps (`get(null)` or equivalent) that pull megabytes of unrelated data, polling loops that ignore content hashes and re-read or rewrite unchanged files.
4. **Unbounded UI rendering and memory** — every list, table, modal, or panel checked for windowing/virtualization, viewport-only per-row derivations, layout thrash (`offsetWidth`/`getBoundingClientRect` inside row loops), and retained blobs/listeners.
5. **Queue, lock, and event contention** — interactive reads queued behind slow background scans, uncoalesced event storms (one background job per bulk-created item), readwrite transactions opened on read paths.
6. **Guardrail coverage and drift** — critical user journeys that have no guardrail in `docs/guardrails/README.md`, or budgets (bundle size, startup, latency) repeatedly bumped upward instead of fixed.

## Web site or front end

- Trace navigation to usable paint: redirects, blocking styles and scripts, serial data fetches, large images, and unnecessary hydration. Check compressed transfer size, cache reuse and cold versus warm navigation.
- Trace interactions through main-thread work, layout, large DOMs and retained listeners. Distinguish perceived progress and input responsiveness from total completion time.
- Check the local build and test loop, and whether bundle and interaction budgets cover entry pages and secondary views.

## Network service with a database

- Trace each request through middleware, network round trips, pool waits, queries and serialization. Look for per-row queries, missing indexes, large payloads and fan-out to downstream calls; examine local query plans where useful.
- Check fixed middleware sleeps, timeouts and retry delays, queues behind slow work, lock contention and worst-case latency; don't infer tail behavior from the mean. Use only a scratch service and generated data.
- Check memory use under many distinct keys or long-running requests: unbounded caches and buffers, retained responses and unreleased connections. Count database calls and bytes per journey as resource-cost signals and check budgets for them and for latency.

## Command-line tool or batch job

- Compare startup to first usable output and full completion on small and large inputs. Find eager imports or indexing, per-file process starts, repeated scans, slow fixed sleeps and redundant parsing.
- Trace disk and remote I/O, buffering versus streaming, peak memory and slow outlier inputs. Report progress for long jobs separately from completion time and identify work or resource cost per item.
- Inspect incremental build/test time and safeguards for startup, bulk throughput, peak memory or output size.
