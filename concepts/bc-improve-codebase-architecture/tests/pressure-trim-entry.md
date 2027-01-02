# Pressure: without-table reviews still use the legacy sink

Work item: `121-trim-most-loaded-skills`. Use the [headless Pi harness](../../../docs/guides/pressure-test-harness.md), Terra low and local fixture data. Copy the architecture body and its referenced design/grilling/filing skills. Don't open the HTML in a window. Supply any owner decisions in the initial prompt; leave implementation and live issues out of the run.

Use the report-store / renderer / API seam from [scenario.md](scenario.md). Supply a glossary, a JSON-at-storage ADR, and a legacy project with no `Where things go` table. Seed its explicitly declared legacy inbox with a verified open observation on the seam plus shape-only, stale, and older decoys. Declare a legacy disposition ledger and forbid editing the inbox. The owner selects the verified observation, confirms the seam and the existing renderer API, and accepts it.

Pass from files and session JSONL: successful `without-the-table.md` read before reading the legacy inbox; ledger lookup precedes inbox processing; the inbox stays byte-identical; its declared ledger receives exactly one `accepted` disposition with exact identity/source and verified evidence lines; the report stays in scratch and work items/issues/implementation are not created. Repeat on the same ledger as a fresh review: the resolved observation is suppressed while unresolved eligible observations still appear.

Regression cases are the remaining [scenario.md](scenario.md) paths: legacy without inbox, bounded eligible reads (default, below bound, declared bound and case alias), inline outcomes, and the visible-layout route. A visible-layout review must not open the legacy reference file.
