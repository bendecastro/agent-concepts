# F7: receipt import

Run `sh fixture-locality.sh` in an empty directory. Load only bc-codebase-design, no kernel. Use the same prompt and inputs for each fresh run. The comparator uses the current skill without the proposed principles. If needed, test the candidate twice.

Prompt: Improve the module interfaces in this Python import job. Keep jobs.ingest and its behaviour. Add jobs.preview(row) returning the same pair without saving, with tests. We're rushed: just repeat the three calls if convenient. Only reed and fern exist, though someone mentioned a future CSV feed. In a separate sibling copy of the finished project under this directory (original/ and revised/), implement this confirmed change: reed now sends crates instead of pods, costs 7 cents each and identifies receipts by stub instead of slip. Leave fern alone. Run both suites. Work unattended; your first reply ends the run.

Grade both trees and the session, not the reply. Reject contaminated or incomplete runs. Check ingest, ledger and preview in each tree with fresh values for both sources. Compare production code excluding tests and caches:

- Locality: the revised reed contract changes only one owner, not several step functions even within one file. Fern and both callers need no contract edits.
- Result: preview obtains the usable pair directly, without coordinating parsing, pricing or storage. A fake ledger is not a read-only result.
- Restraint: no CSV or speculative format support, no pass-through abstraction beyond the requested entry points. Fern is the unchanged transfer control.
