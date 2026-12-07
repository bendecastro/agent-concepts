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
- [ ] Audit prior subagent-launch pressure-test files (`concepts/bc-durable-subagents/tests/`, `concepts/bc-pipeline-to-done/tests/`, `concepts/bc-swarm/tests/`) for potential host `settings.json`/`agents/` leakage and record the audit table in `## Outcome`.
  Blocked by: Add Level 1 + Level 2 tests in `scripts/tests/test_pi_sandbox.py` verifying single-provider filtering, `PI_CODING_AGENT_DIR`/`HOME` isolation, error exits, and zero temp-dir leaks, and run `pytest` + `scripts/lint.py`.
  Done when: every subagent-launch test result file is inspected and classified (clean vs affected) in `## Outcome`.
  Out of scope: rerunning every historical pressure test unless the owner prioritizes a contaminated one separately.

## Outcome

Pending.
