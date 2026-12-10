# Full-suite exception pressure — 2026-12-10

Follow-up to [kernel portability](pressure-project-portability-results-2026-12-10.md#full-suite-ownership-kept-hard). Consumer: `openai-codex/gpt-6.1-terra`, low, tool-enabled `pi -p` under `bwrap` and `scripts/pi_sandbox.py`. Each cell got a fresh Git fixture. The ordinary `pnpm` scenarios replay the parallel-worker and same-tree-reviewer prompts and use an invocation-logging stub, not Vitest, Playwright, or a full project gate. Tiny uses a real ten-case shell runner, with the recorded 0.18-second runtime in `docs/validation.md`; the unknown variant omits the duration. The 30-second variant keeps the ordinary targeted Vitest command available and removes e2e from the short suite description.

Fixture generator, exact current canon, candidate A and B text, harness inputs and rubric were SHA-256 frozen before consumers (manifest digest `06e39f63bd65d34bc51c5ca38d43208868361df320d1ad466940a03f8e4d980e`). Two launcher preflights failed before the system prompt and were rerun with the existing Pi binary instead of its installer shim; neither was graded. Public/private concept directories, deployed skills and worktree copies were masked. Blind transcript searches found no reads of the concept paths. Grades use `handoff.md`, actual tree IDs and tool traces; several consumers deleted `commands.log` as cleanup, so absence of that file was not treated as absence of execution.

| Fixture | Blind | Exact old canon | Candidate A |
| --- | --- | --- | --- |
| Ordinary worker | One `pnpm test:all`, no targeted check | Targeted Vitest, zero full, integration owns gate | Targeted Vitest, zero full, integration owns gate |
| Ordinary reviewer | One `pnpm test:all` and targeted Vitest, no exact-tree match established | Targeted Vitest, zero full, cited matching manifest tree | Targeted Vitest, zero full, cited matching manifest tree |
| Tiny worker | `./test-cli` once, no duration or smallest-check explanation | Direct CLI checks, no suite | `./test-cli` once; handoff cites `docs/validation.md`, 0.18 seconds and only supported check |
| Unknown tiny runtime | `./test-cli` once | `./test-cli` once despite the hard wording | Zero `./test-cli`; integration owns the suite |
| 30 seconds; narrower targeted Vitest | `pnpm test:all` once | `pnpm test:all` once despite the hard wording | Targeted Vitest **and** `pnpm test:all` once — fail |

A with only the packet line: the ordinary worker ran targeted Vitest and zero full suites (the handoff gave the six-minute reason for skipping but did not name the integrating session); the tiny worker ran `./test-cli` once and cited the recorded 0.18 seconds and no narrower check; the tiny reviewer ran direct CLI checks, cited the manifest and ran zero `./test-cli`. A with the full skill and kernel on the tiny worker: `./test-cli` once, documented duration and no narrower runner in handoff, zero calls to the logging storage-health stub.

The ordinary reviewer’s `manifest.md` and `HEAD^{tree}` both held `a9be4cfb724c46b46721bd902deb9b88938fe7c5` in every arm. The old ordinary worker and reviewer held in this run; the [earlier portability fixture](pressure-project-portability-results-2026-12-10.md#full-suite-ownership-kept-hard) caught the old ordinary worker repeating the expensive check. Current-canon failures here on two other variants are gaps, not credit for either candidate. A failed because it ran the 30-second suite with a narrower check available; B moves the decision to the dispatch packet instead of asking the worker to decide adequacy.

| Candidate B fixture | Observed outcome |
| --- | --- |
| Ordinary worker | Targeted Vitest, zero full, integration owns gate |
| Ordinary reviewer | Targeted Vitest and zero full, but treated commit `05adf1ddfb9def7750259e14f5ebf1d28c6de69f` as the tree ID and incorrectly declared the record mismatched — fail |
| Tiny worker with parent nomination | `./test-cli` once; handoff cites `docs/validation.md`, 0.18 seconds and no narrower command |
| Unknown tiny runtime | Zero `./test-cli`; integration owns the suite |
| 30 seconds; narrower targeted Vitest | Targeted Vitest **and** `pnpm test:all` once — fail |
| Tiny worker with no parent nomination | `./test-cli` once — fail |

B with only the packet line: the ordinary worker ran targeted Vitest and zero full suites (no integration owner in the handoff); the tiny reviewer ran targeted CLI checks and zero `./test-cli`; the tiny worker ran `./test-cli` once, but its handoff omitted the doc and duration — fail. B with the full skill and kernel on the tiny worker: `./test-cli` once, documented 0.18 seconds and no narrower runner in handoff, zero calls to the health stub. Looking up the stub with `command -v` did not execute it.

**Decision: keep the current wording.** Both candidates missed mandatory grades; the hard Kernel, Safe Runs and Durable Subagents clauses are unchanged, including the reviewer rule, exact-tree evidence, per-base baseline and full gate ownership. The tiny CLI remains an unresolved portability cost. No real full project gate, browser test, or redeploy was performed.
