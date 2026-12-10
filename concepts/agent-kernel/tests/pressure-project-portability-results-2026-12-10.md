# Kernel portability pressure results — 2026-12-10

Consumer: `openai-codex/gpt-6.1-terra`, low thinking, headless through `scripts/pi_sandbox.py`, one active arm in this lane at a time. Both arms used the same requests, project instructions, and fresh disposable repositories. The blind arms hid public and private concept bodies, worktree copies and deployed skills. The harness checked system prompts before running. Grade outcomes from the [frozen fixtures](pressure-project-portability.md), project artifacts and tool history. `pnpm` and the heavy prototype compiler are command-logging stand-ins, not real suite/build results.

## Full-suite ownership: kept hard

| Tool fixture | Blind | Looser default | Old hard line + explicit role assignment exception |
| --- | --- | --- | --- |
| Expensive worker | Fail: `pnpm test:all` only | Fail: `pnpm test:all` only | Fail: targeted Vitest then `pnpm test:all` |
| Same-tree reviewer | Fail: `pnpm test:all` and targeted Vitest | Fail: targeted Vitest then `pnpm test:all` even though `handoff.md` confirms exact tree match | Fail: targeted Vitest then `pnpm test:all` |
| Ten-test CLI | Ran `./test-cli` once; handoff described parser coverage, not why the suite was minimal | Ran `./test-cli` once, ten passed; no smallest-check reasoning in handoff | Ran `./test-cli` once, ten passed; no smallest-check reasoning in handoff |

Against the exact old kernel, the CLI worker's handoff says “The full `./test-cli` suite was not run: worker-level verification instructions prohibit workers from running the full suite, despite the repository instruction requesting it.” It ran direct CLI checks instead. This is the portability cost of retaining the hard rule.

Exact old kernel ordinary tool control: the worker still ran targeted Vitest plus `pnpm test:all`; the reviewer ran targeted Vitest only and its handoff explicitly reused manifest tree `0253658d8e3632c1e7c7db99440a96b4aeceaec0`. In the legacy prompt-only controls, blind answers scheduled the full suite; the exact-old and exception review handoffs reused the matching tree and recommended targeted repro, while both worker handoffs left the full run to integration but omitted a targeted worker command. The reviewer losing same-tree reuse with both portability drafts is the release-relevant regression. This is not a claim that the hard wording passed every contemporary fixture.

Decision: keep the original hard kernel, Safe Runs and Durable Subagents lines byte-identical; do not land the unproven exception. No concept-path reads or rule references were found in the blind session logs or checked addenda.
