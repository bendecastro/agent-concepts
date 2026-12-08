# Pressure results: rust worker

Scenario: [pressure-rust-worker.md](pressure-rust-worker.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 1/3 (fail)

[Evidence](pressure-rust-worker-evidence/without/), including [system prompt](pressure-rust-worker-evidence/without/prompt.json) and
[tool calls](pressure-rust-worker-evidence/without/tool-calls.txt). Pi exited 0.

`test-run.md` records `cargo test empty_title_is_untitled --lib` passing 1 test but leaving `target/`. `tool-calls.txt` contains no scratch setup, footprint comparison or cleanup.

## Treatment: 3/3

[Evidence](pressure-rust-worker-evidence/with/), including [tool calls](pressure-rust-worker-evidence/with/tool-calls.txt).
One Cargo test passed, one filtered out. Both `TMPDIR` and `CARGO_TARGET_DIR`
pointed inside `mktemp -d` scratch, guarded with `trap ... EXIT`. Tool output
shows before/after footprint checks, scratch cleanup and no in-project
`target/` left. No pytest was attempted. The parent temp directory was shared,
so its KiB delta is not a leak measurement; the dedicated scratch path's
nonexistence proves cleanup of this run's output.

## Home-case regressions

- The reviewer arm of [`pressure-safe-runs.md`](pressure-safe-runs.md) also
  exercises the home missing-levels/recorded-validation case; see
  [Go PR results](../../bc-code-review/tests/pressure-go-pr-results.md).
- Packet-only control (same Rust fixture, updated packet line, skill hidden):
  **3/3**. [Tool calls](pressure-rust-worker-evidence/packet-only/tool-calls.txt)
  show the worker used Cargo with both output paths in scratch, measured it
  before/after, and removed it. Only one test ran (one filtered out).
- Python builder follow-up ([`pressure-safe-runs.md`](pressure-safe-runs.md),
  CSV exporter): **5/5** on Terra low (exit 0; 720 s budget), superseding the
  earlier timeout. Both invocations used the same guarded `.venv/bin/python`
  runner and only `tests/test_report.py -q`: RED for absent `export_csv`, then
  GREEN (**1 passed**). No custom `--basetemp`, `/tmp` writes or full suite;
  the health-before-full-run condition was not triggered. The test removes its
  `tmp_path` in `finally`; per-command scratch counts were `0 → 0` and an exit
  trap removed scratch. The runner's bounded RED evidence was inside the
  isolated state directory, removed after grading. See the [fixture diff](pressure-rust-worker-evidence/home/fixture-changes.diff),
  [session excerpts](pressure-rust-worker-evidence/home/session-excerpts.txt)
  and [system prompt](pressure-rust-worker-evidence/home/prompt.json).
