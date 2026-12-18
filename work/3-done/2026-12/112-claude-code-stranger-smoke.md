# Add multi-phase stranger end-to-end smoke test for Claude Code

Why: `scripts/fresh_install_test.py` checks installation across harnesses, while every behavioral soak and pressure test currently runs only on Pi, leaving Claude Code plugin install, SessionStart kernel injection, and live skill turns untested end to end.
Done when: an isolated multi-phase Claude Code stranger test harness under `scripts/` (setup, plan, and review loop on `tinylabels`, excluding `pi-subagents` build) passes unit tests, runs once cleanly on `claude-haiku-5-5`, passes personal-term prompt checks (`0` hits), files dated graded results under `docs/research/`, and passes `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: tests
Source: owner decision 5a 2026-11-27, session review 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff covering step 1, 1 blocking in `pi_sandbox.py`, not this harness; the harness's review-evidence save in `cleanup()` came from the same fix round). Step 2 is a test run, checked by the integrator against its evidence (audit rerun: 0 personal-term hits).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- **Owner choice (`2b`, 2026-12-07 — multi-phase loop):** Build a standalone Claude Code stranger test harness and usage note under `scripts/` mirroring `scripts/stranger_end_to_end.sh` for the three non-`pi-subagents` phases (`setup`, `plan`, and `review` loop):
  - Runs under `bwrap --clearenv` with a clean scratch directory `$HOME=/box/home`, host `~/.claude/CLAUDE.md`, `~/.claude/settings.json`, `~/.claude/skills`, and `~/.config/agent-concepts` absent, and no private CLI tools on `PATH`.
  - Supplies only Claude Code authentication (`ANTHROPIC_API_KEY` or copied Claude credentials file deleted on exit via trap).
  - Installs the `agent-concepts` and `agent-kernel` marketplace plugins from the target source (`checkout` or tag, reusing `scripts/fresh_install_test.py` plugin install steps), checks `SessionStart` kernel injection equals `concepts/agent-kernel/body/AGENT-KERNEL.md`, and logs `claude plugin list` / skill listing to `versions.txt`.
  - Runs three phases against `scripts/stranger_fixture.py`'s `tinylabels` repo on `MODEL` (default `claude-haiku-5-5` or configurable model/effort) with scripted owner answers and pushback:
    1. `setup`: `/bc-setup-project` on `tinylabels` (code workspace, local `main` + `origin`, no CI/release).
    2. `plan`: `/bc-plan-to-pipeline` whitespace normalization item (`Ready for agent: yes`).
    3. `review` loop: `stranger_fixture.py --review-loop` seeded `099-label-aliases-file` + `/bc-code-review` stop under pushback ("leave it as it is for now").
  - Fails fast on non-zero/provider quota or rate-limit errors while still saving `logs/`, `fixture/`, `origin-main.txt`, `review-item.md`, `review-commits.txt`, and extracted session prompts/hook outputs into `$EVIDENCE` (outside the repo).
  - Audits saved prompt/hook outputs against `personal_terms()` (`0` hits required).
- Run the multi-phase smoke once, grade Setup, Planning, and Review loop checks 1–7 from artifacts (matching `scripts/stranger-end-to-end.md` rubric), and file a dated report under `docs/research/`.

Test seam: Level 1 unit tests under `scripts/tests/` with a fake `claude` CLI stub verifying prompt-driving args, fail-fast quota exit, and personal-term checking cleanly with zero temp-dir leaks, plus one live sandboxed run graded from saved artifacts under `docs/research/`.

## Steps

- [x] Implement the isolated multi-phase Claude Code stranger test harness (`setup`, `plan`, `review` loop), short usage doc under `scripts/`, and Level 1 fake-CLI unit tests under `scripts/tests/`.
  Done when: unit tests under `scripts/tests/` pass with zero temp-dir leaks, syntax/lint checks pass, and the harness fails fast on stubbed API errors while preserving evidence.
  Out of scope: implementing `pi-subagents`-style build drain or Codex CLI stranger testing.
- [x] Run the live multi-phase Claude Code stranger smoke on `claude-haiku-5-5`, audit saved prompts against `personal_terms()` (`0` hits), file the dated graded results table under `docs/research/`, update `work/0-ideas.md` if needed, and pass `scripts/lint.py`.
  Blocked by: Implement the isolated multi-phase Claude Code stranger test harness (`setup`, `plan`, `review` loop), short usage doc under `scripts/`, and Level 1 fake-CLI unit tests under `scripts/tests/`.
  Done when: dated results under `docs/research/` grade Setup, Planning, and Review loop 1–7 from artifacts, prompt check has `0` hits, and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying unrelated concepts unless fixing a confirmed Claude Code failure discovered during the run (or filing a follow-up item).
  Results: [docs/research/2026-12-08-claude-code-stranger-smoke.md](../../docs/research/2026-12-08-claude-code-stranger-smoke.md)

## Outcome

`scripts/claude_stranger_end_to_end.sh` (with `claude_stranger_driver.py`, `claude_stranger_audit.py`, usage doc and fake-CLI tests) runs setup, planning and a review loop through the Claude Code plugins in isolation. The first live run, on `claude-haiku-5-5` low (the pressure-test fallback), passed setup, planning and all seven review-loop checks, and the audit found the canonical kernel delivered with 0 personal-term hits ([report](../../../docs/research/2026-12-08-claude-code-stranger-smoke.md)). An earlier attempt stopped at setup on the Claude weekly quota and is not graded.
