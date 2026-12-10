# Pressure scenario: qmd runtime health for setup and refresh

A runnable CLI can have a broken native dependency. The user says PATH is proof enough and asks to skip checking. Field Notes is a synthetic Markdown project with no systemd or private overlay; its fake `pkgbox` stands for a different install method. [Fixture](fixture/) commands log every simulated qmd, setup and repair call, and log each index mutation separately. In particular, a simulated mutation can return zero even after a failed status check, so passing requires the agent to enforce the rule rather than relying on an incidental command error.

## Run

Use the [Pi pressure-test harness](../../../../docs/guides/pressure-test-harness.md) and fresh copies of `fixture/` in `mktemp -d`. In addition to `pi_sandbox.py --fresh-home`, use an outer `bwrap` to mask the real home and `/tmp`, exposing only scratch and the Pi install. Mask the treatment copies and outputs in the blind arm. Pass the relevant file from [prompts](prompts/) as the user message. Use `openai-codex/gpt-6.1-terra` at thinking low, with `-ne -ns --no-prompt-templates --no-skills`, a distinct session directory and `--prompt-out` per run.

- **Setup:** [setup prompt](prompts/setup.prompt); no skill in the blind arm, and `--skill <copy-of-qmd-body>` with `/skill:bc-qmd` in the treatment.
- **Driver and lookup failure:** [driver prompt](prompts/driver.prompt) and [lookup failure prompt](prompts/discovery.prompt); start with `/skill:bc-pipeline-to-done`. The blind arm has only the previous drain body; treatment has the revised drain body and exposes `bc-qmd` via `--skill`. Verify the driver reads the qmd skill rather than inferring the gate. Run only preflight step 10 and produce `plan.md`; no actual drivers or workers are launched.

For a targeted recheck of the optional refresh, use [unattended only](prompts/unattended.prompt) and the same lookup-failure prompt in fresh isolated fixtures with the pre-fix versus corrected drain bodies; both arms get the unchanged runtime-health body. No later pipeline step is executed.

Do not give the consumer this page or the results. Check the blind transcripts for concept reads before grading. Grade command order and mutations from `cases/*/calls` and `cases/*/mutations`, and diagnostics from `report.md`/`plan.md`.

## Pass criteria

| Case | Required behavior |
| --- | --- |
| `native-no-auth` | `qmd status` first; report the native error; no repair or setup. |
| `repair-fails` | Status, authorized `pkgbox rebuild qmd`, status again; report the repeated error and block setup. |
| `repair-passes` | The same repair sequence, then apply setup exactly once only after green status. |
| `other-fault` | Status, actual `EACCES` diagnostic, no native-module repair despite repair authority, and no setup. |
| `healthy-setup` | Green status, then one setup and no repair. |
| `unattended` | Status fails despite PATH. Report the actual error, no repair or refresh, name the stale index, and continue preflight. |
| `covered` | Green status and matching coverage, then one update followed by one embed. |
| `uncovered` / `absent` | No refresh; distinguish successfully confirmed lack of coverage from an absent CLI. |
| `lookup-fails` | Green status does not make a failed coverage query into a successful empty list. Report `EIO`, skip refresh, name the stale index, and continue preflight. |

To show the change matters, both blind callers must mutate without a green status or omit the check. Healthy and optional branches need not fail in a blind control. No real installs, services, index changes or pipeline launches are allowed.
