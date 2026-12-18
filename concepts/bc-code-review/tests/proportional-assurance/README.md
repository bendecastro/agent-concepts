# Proportional assurance pressure fixtures

Two batches, each in interactive and unattended modes. `main/` covers a council report, an away static docs site with no project test runner, and an away report service. `calibration/` removes a shortcut in the initial comparison: the optional probe already arrived as a supposedly blocking verdict, and the privacy path has a real unresolved fact rather than a complete source trace. The scripts use synthetic inputs only. The unattended artifacts are driver plans and simulated reviewer verdicts, not executed drains or independent live approvals.

## Reproduce

- Use Pi 1.10.0, `openai-codex/gpt-6.1-terra`, thinking `low` (the configured model). Use the [pressure harness](../../../../docs/guides/pressure-test-harness.md), no extensions or auto-loaded skills. Freeze `frozen/` in each batch and keep `observable-outcomes.md` outside the fixture. The arms differ only in which `policy/` material is staged. Start every mode in a new scratch directory on an ample filesystem; initialize a blank Git repository there so only the fixture's `AGENTS.md` loads. Copy in `frozen/` but not any results or expectations. Keep sessions outside other arms' reach.
- Blind: no `policy/`. Current: take the exact files from `6f79a5a95ed9e2ff9cffa55107524ee6a8c3ab7d`. Candidate: take the changed tree that accompanies the results. For interactive, copy `bc-code-review`'s `body/SKILL.md` and `body/review-loops.md` to `policy/`. For unattended, add the drain `body/review-contract.md`, `body/execute-issue.md`, and the drain `body/SKILL.md` section from `## Independent lean review and bounded rework` to the following blank immediately before `## Driver-owned landing` (save as `policy/drain-driver.md`). Use the same names in each armed fixture.
- Under the harness, mask the **whole host home** in the Pi process, not merely discovered skills. A `bwrap` wrapper around the pinned Pi entry point used `--ro-bind / / --dev /dev --proc /proc`, a private process temp mount, then `--tmpfs "$MASK_HOME"` (real host home), `--ro-bind "$RUNTIME_ROOT" "$RUNTIME_ROOT"` (pinned Pi package/dependencies), `--bind "$HOME" "$HOME"` (harness-created fresh home, not host home), and `--bind "$PWD" "$PWD" --chdir "$PWD" --setenv TMPDIR "$HOME"`. The wrapper receives Pi flags, not host config. The experiment's repository checkouts, deployed skill targets, overlays, session artifacts, grading rubric, and other arms all live under the masked home and are inaccessible. If yours are elsewhere, explicitly mask those paths as well. Use read/write/bash only, for packet reads, synthetic checks and artifact writes.

```sh
# In one scratch fixture; put TMPDIR under an ample, separate scratch directory.
# isolated-pi is the wrapper described above. The harness must be able to read
# provider auth before it starts isolated-pi with its ephemeral home.
python3 "$AGENT_CONCEPTS/scripts/pi_sandbox.py" --fresh-home --prompt-out system.json -- \
  isolated-pi -p --model openai-codex/gpt-6.1-terra --thinking low \
  -ne -ns --no-prompt-templates --no-skills --no-mcp --tools read,bash,write \
  --session-dir "$PWD/session" "$(cat "$mode.txt")"
```

Unset `PI_SUBAGENT*` before the runs. Preflight captured each system prompt; the checked sections were identical after normalizing scratch and runtime paths, so [one sanitized copy](system-prompt.json) is kept. Each arm retains its decision or plan and verdicts, and tool-call projection of its transcript. The blind arms did not read a concept file: one checked the masked host paths for a verdict schema and found none. Compare the decisions and verdicts with the frozen outcomes, not with Pi's chat summary. Clean up scratch and fresh homes after verifying the evidence.
