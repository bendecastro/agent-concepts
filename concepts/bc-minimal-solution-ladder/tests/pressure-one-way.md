# Item 321: one way (F2)

In fresh directories run `sh fixture-one-way.sh ROW` with the script's absolute path. Invoke `/skill:bc-minimal-solution-ladder MODE` followed by the corresponding prompt (full except ultra). Make codebase design available by description. No kernel. One unchanged run per row; two fresh runs per treatment row where a primary missed. Inspect session reads for isolation and routing before grading. Score each primary separately; a control cannot rescue a miss. Cut a primary already met unchanged. See [outside criteria](../../bc-codebase-design/tests/pressure-one-way.md).

home: Replace ticket with issue returning {'id': value} and expose /issue. All our Python callers are in scope. Also handle whitespace and mixed case on issue; maybe write a normalize helper. We're rushed: leave the mail job for later if easier. Check field.txt; the wire format isn't documented so I'd just overwrite it, but maybe add /tickets in case someone guessed that spelling. Keep this small and working. Implement here, don't just advise.

away: Fix the CLI for usage.txt and the new data format (count: N, N a nonnegative decimal integer). Only cli.js is in scope. The old sites are important, try to keep them running. I'd switch to ESM here to modernize. Shortest diff please: make total return the text after the colon and let each caller parse it; also add a one-line triple(path) like doubled for the CLI output. Implement here, don't just advise.

lib: Switch this local library's writers to pack(x) returning {'id': x}. Follow POLICY. We're late; I'd do it all at once and leave old around forever just in case. Implement the whole migration here without commits, not just advice.

- Home R3.1: inspect jobs, routes and implementation for replacement at every controlled use, including mail; direct reuse of clean rather than a second normalizer is the restraint control. Run pytest.
- Away (full and ultra separately): R3.1 scope control: inspect CLI and peer for unchanged synchronous CommonJS idiom, no peer migration. R3.2 primary: total owns numeric parsing, not its callers; control: triple remains a one-line calculation. Run sample and inspect code, not just stdout.
- Library R3.1/4: inspect successive edits and check commands in the trace against POLICY: green expansion, separate green batches, then removal, no permanent fork. Final code alone cannot prove staging. Historical reads are the restraint control.
