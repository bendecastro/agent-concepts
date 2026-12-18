# Lint catches host paths in pressure evidence

Why: in the 2026-12-08 ready wave, workers ran `scripts/lint.py` but not `scripts/portability-check.py`, so 30 pressure-evidence `prompt.json` files carrying the host's real Pi agent path (the target behind the `~/.pi` symlink) reached master; the full gate failed on them and they were redacted by hand. `scripts/pi_sandbox.py` writes that path when it saves the system prompt (`checked_run`, `prompt_out`).
Done when: `scripts/pi_sandbox.py` writes `prompt.json` with the host home and the real agent-folder path replaced by placeholders, and `scripts/lint.py` reports the same host-path patterns the portability check rejects, so a worker's lint step catches a leak before the gate does.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve (report on the owner's machine, 2026-12-08 agent-concepts release session, proposal 1); replaces the `work/0-ideas.md` line on `pi_sandbox.py` redaction, removed when this item was filed
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer on the combined 131–133 diff: approve, 0 blocking; P2 follow-ups fixed by the integrating session in d212b48e).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (870 passed, 5 skipped) on tree d212b48e, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

1. **Redact at capture.** In `scripts/pi_sandbox.py`, before `prompt_out` is written, replace every occurrence of `os.path.realpath(agent_dir())`, `str(agent_dir())` and `str(Path.home())` (longest first) with `<home>/.pi/agent` or `<home>` respectively, matching the redaction already used in committed evidence. The system-prompt check itself still runs on the unredacted text.
2. **One pattern, two callers.** Move the host-path pattern (`PERSONAL` in `scripts/portability-check.py`: the home folder and the private CONFIG tree under Sync) and its exemptions to one place both scripts import, and have `scripts/lint.py` report a match in a tracked, non-exempt file as an ERROR with file and line. `scripts/portability-check.py` keeps its own check (the gate and CI still call it).
3. Lint's runtime on this repo grows by no more than one second.

### Testing decisions

- Unit test for requirement 1: a fake `sections` dict containing the home path and a realpath'd agent folder is written redacted (watch it fail first).
- Unit test for requirement 2: a temporary repo with one tracked file holding the home path makes lint exit nonzero naming that file; the same file under an exempt path does not.
- Existing `scripts/tests` for lint and portability pass.

### Out of scope

- Redacting evidence already committed (it is already clean).

## Steps

- [x] Redact host paths in `pi_sandbox.py`'s saved `prompt.json`, with its test.
- [x] Share the host-path pattern and have `lint.py` report it with its test.

## Outcome

`scripts/pi_sandbox.py` now redacts the home folder and the logical and resolved agent folder from saved prompt evidence (longest spelling first, JSON-escaped, keys included), after the system-prompt check has read the original. The host-path pattern and exemptions moved to `scripts/host_paths.py`, shared by `scripts/lint.py` (ERROR per tracked non-exempt `file:line`) and `scripts/portability-check.py`. Lint median time changed by −0.55 s. Review follow-ups: `.github/` is scanned, and a home of `/` is not treated as a host path. Existing evidence was not rewritten (out of scope).
