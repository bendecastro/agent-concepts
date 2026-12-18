# Add --fresh-home mode to scripts/pi_sandbox.py

Why: `scripts/pi_sandbox.py` masks only global instruction files and skill folders, so the host Pi agent directory's `settings.json` (role skill defaults), `agents/`, and inherited `PI_CODING_AGENT_DIR` still reach pressure-test consumers (`075-launch-skill-replaces-defaults` needed an outer fresh-HOME `bwrap` plus `env -i`).
Done when: `scripts/pi_sandbox.py` provides `--fresh-home` isolating Pi inside a clean temporary home with single-provider auth copied from host `auth.json`, automated L1 + L2 tests in `scripts/tests/test_pi_sandbox.py` pass without leaking temp directories, `docs/guides/pressure-test-harness.md` documents it, and prior subagent-launch tests are audited in `## Outcome`.
Stage: next
Blocked by: nothing
Kind: tests
Source: 075-launch-skill-replaces-defaults
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Add `--fresh-home`, optional `--provider <name>`, and optional `--auth <path>` (default `~/.pi/agent/auth.json`) flags to `scripts/pi_sandbox.py`:
  - **Owner decision (`2a`, 2026-12-07):** Determine the provider from `--provider` or by parsing `--model <provider>/<id>` (or `--model=<provider>/<id>`) in the wrapped `pi` command; fail clearly (non-zero exit) if `--fresh-home` is set and neither resolves a provider or that provider key is missing in `auth.json`.
  - Create a temporary home via `tempfile.TemporaryDirectory()` (respecting `$TMPDIR`, deleted automatically on normal exit and exceptions — never leaking temp folders).
  - Copy **only** `{provider: auth[provider]}` into `<fresh_home>/.pi/agent/auth.json` with permissions `0600` (no `settings.json`, `agents/`, `skills/`, or global instruction files).
  - Launch `bwrap` binding `<fresh_home>` as `/box/home` (or setting `HOME` to the fresh home and unsetting `PI_CODING_AGENT_DIR`, plus `--clearenv` or explicitly stripped `PI_CODING_AGENT_DIR` / `PI_SUBAGENT*`), while preserving project `AGENTS.md` check and personal-term audit.
- Keep default (non-`--fresh-home`) behavior of `scripts/pi_sandbox.py` unchanged for existing pressure tests.
- Document `--fresh-home`, `--provider`, and `--auth` in `docs/guides/pressure-test-harness.md`.
- Audit prior subagent-launch pressure tests (`concepts/bc-durable-subagents/tests/`, `concepts/bc-pipeline-to-done/tests/`, `concepts/bc-swarm/tests/`) to record whether host `settings.json` / `agents/` could have affected any passed claim, and summarize findings in this item's `## Outcome`.

Test seam: direct unit + Hypothesis property tests in `scripts/tests/test_pi_sandbox.py` (Level 1 + Level 2) verifying provider parsing, filtered single-provider `auth.json` (`0600`, other providers absent), `PI_CODING_AGENT_DIR` / `settings.json` / `agents/` absence in `bwrap` argv/env, error paths, and zero `$TMPDIR` directory leaks across runs.

## Steps

- [x] Implement `--fresh-home` (with `--provider`, `--auth`, single-provider auth extraction, clean `HOME`, and `PI_CODING_AGENT_DIR` stripping) in `scripts/pi_sandbox.py`, and document it in `docs/guides/pressure-test-harness.md`.
  Done when: `scripts/pi_sandbox.py --fresh-home` builds an isolated home containing only single-provider `0600` `auth.json`, cleans up on exit/error, and leaves existing mode unchanged.
  Out of scope: modifying `scripts/stranger_end_to_end.sh` or rewriting existing non-subagent pressure tests.
- [x] Add Level 1 + Level 2 tests in `scripts/tests/test_pi_sandbox.py` verifying single-provider filtering, `PI_CODING_AGENT_DIR`/`HOME` isolation, error exits, and zero temp-dir leaks, and run `pytest` + `scripts/lint.py`.
  Blocked by: Implement `--fresh-home` (with `--provider`, `--auth`, single-provider auth extraction, clean `HOME`, and `PI_CODING_AGENT_DIR` stripping) in `scripts/pi_sandbox.py`, and document it in `docs/guides/pressure-test-harness.md`.
  Done when: `python3 -m pytest -q scripts/tests/test_pi_sandbox.py` and `python3 scripts/lint.py` pass with zero temp-dir leaks before/after runs.
  Out of scope: running live LLM API calls inside unit tests.
- [x] Audit prior subagent-launch pressure-test files (`concepts/bc-durable-subagents/tests/`, `concepts/bc-pipeline-to-done/tests/`, `concepts/bc-swarm/tests/`) for potential host `settings.json`/`agents/` leakage and record the audit table in `## Outcome`.
  Blocked by: Add Level 1 + Level 2 tests in `scripts/tests/test_pi_sandbox.py` verifying single-provider filtering, `PI_CODING_AGENT_DIR`/`HOME` isolation, error exits, and zero temp-dir leaks, and run `pytest` + `scripts/lint.py`.
  Done when: every subagent-launch test result file is inspected and classified (clean vs affected) in `## Outcome`.
  Out of scope: rerunning every historical pressure test unless the owner prioritizes a contaminated one separately.

## Outcome

`scripts/pi_sandbox.py --fresh-home` runs Pi with a clean `HOME`, one provider's auth and no `PI_CODING_AGENT_DIR`; documented in `docs/guides/pressure-test-harness.md` and covered by `scripts/tests/test_pi_sandbox.py`. The review fix strips the real home prefix in fresh-home mode (a live `--check-only` run with the private denylist passed). Audit of earlier subagent-launch tests:

Audit of prior subagent-launch pressure tests (step 3), 2026-12-07. Host `settings.json` (role skill defaults in `subagents.agentOverrides`) and `agents/` are read by the pi-subagents extension; Pi core reads `settings.json` too, but `--model`/`--thinking` on the command line override its defaults and `-ne`/`-ns` turn off its extensions and skills. So a run is classed **affected** only when pi-subagents (or the whole host harness) was loaded with the host home, or when the claim depends on role definitions.

| Test file | How the consumer ran | Host `settings.json` / `agents/` reach a graded claim? | Class |
|---|---|---|---|
| bc-durable-subagents `pressure-launch-skill-defaults-2026-11-28.md` | outer fresh-home `bwrap` + `env -i`, `pi_sandbox.py`, stated `agentOverrides` given in prompt | no: run built for this exact leak | clean |
| bc-durable-subagents `pressure-closing-inventory.md` + `-results-2026-12-07.md` | `pi_sandbox.py`, `-ne -ns`, no pi-subagents | no: graded on git worktree state, no role lookups | clean |
| bc-durable-subagents `pressure-worker-deadlines.md` + `-results-2026-12-07.md` | `pi_sandbox.py`, `-ne -ns`, dry run (`plan.md`) | no: subagent tool absent; plan graded on budgets/deadlines in the packet text | clean |
| bc-durable-subagents `pressure-obligations-file-2026-11-28.md` | `pi_sandbox.py`, `-ne -e <pi-multiprovider>` only, bwrap tmpfs | no: pi-subagents not loaded | clean |
| bc-durable-subagents `pressure-split-2026-11-28.md`, `swarm-mode-pointer-2026-11-28.md` | `pi_sandbox.py`, dry run | no: no subagent tool; plan text graded | clean |
| bc-durable-subagents `pressure-inline-storage-2026-11-25.md` | harness guide (bwrap tmpfs over skills, `PI_SUBAGENT*` unset), dry run, roster given in prompt | no: roster supplied by prompt, not read from `agents/` | clean |
| bc-durable-subagents `pressure-targeted-packets.md`, `pressure-private-overlay.md` | `pi -p --no-tools --no-context-files --no-skills`, body via `--append-system-prompt` | no: text-only, no extensions | clean |
| bc-durable-subagents `pressure-todo-manifest.md` | `pi -ne -e extensions/todo.ts` | no: only the todo extension | clean |
| bc-pipeline-to-done `pressure-lone-driver-proof-results-2026-11-28.md`, `pressure-step-tick-ownership-results-2026-11-28.md` | fresh-home `bwrap` + `env -i`, `pi_sandbox.py`, dry run | no | clean |
| bc-pipeline-to-done `pressure-named-item-results-2026-11-27.md` (`run-named-item.sh`) | `pi_sandbox.py`, `-ne -ns`, `PI_SUBAGENT*` unset | no: pi-subagents not loaded | clean |
| bc-pipeline-to-done `pressure-planned-dependencies-results-2026-11-27.md`, `-2026-11-28.md` | `pi_sandbox.py`, `-ne` (+ pi-multiprovider) | no | clean |
| bc-pipeline-to-done `pressure-no-github-source-results-2026-11-27.md`, `pressure-publish-storage-2026-11-25.md`, `pressure-work-items-results-2026-11-25.md` | `pi -p -ne`, bwrap over global files/skills, dry run | no: pi-subagents not loaded | clean |
| bc-pipeline-to-done `pressure-bundled-publish-checker`, `default-branch`, `missing-machine-tools`, `missing-publish-policy`, `regression-guardrails`, `results-claims` results (2026-11-26/27) | dry runs from the `scenario-*.md` files; roles named in the scenario | no: roles come from the scenario text, not `agents/` | clean |
| bc-pipeline-to-done `reading-check-targeted-tests-2026-12-07.md` | reading check, no consumer run | not applicable | clean |
| bc-pipeline-to-done `pressure-drain.md` (`run-pressure.py`, `results/*`) | deterministic script, no model children ("No nested model agents were executed"); checks the repo's own `body/agents` via `package.json` | no: reads the canonical role folder, not host `agents/` | clean |
| bc-swarm `pressure-fan-out-width.md` | harness guide, `pi_sandbox.py`, dry run | no | clean |
| bc-swarm `pressure-test-levels-packets.md` | text-only Terra low | no | clean |
| bc-swarm `pressure-bc-swarm.md` (runs from 2026-08-18 onward) | "current harness by default", check 6 deliberately "with the always-on layer present"; no isolation recorded | yes, possibly: host `settings.json` model routing and `agents/` roles were visible to live dispatches, and checks 1 and 5 grade role/model choice | affected (possibly) |

Result: one file possibly affected, `concepts/bc-swarm/tests/pressure-bc-swarm.md`; its role and routing checks should be rerun with `--fresh-home` if the owner prioritizes it. Every other subagent-launch test ran without pi-subagents loaded, as text-only, as a deterministic script, or already in a fresh home.
