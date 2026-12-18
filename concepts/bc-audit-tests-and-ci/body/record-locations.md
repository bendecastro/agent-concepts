# Where to look for check records

Use only the sources that match this project. A checked-in workflow is evidence
of wiring, not a record that something ran. Keep the identity of the candidate
tree, job, attempt and runner if available.

| Surface | Start here | Read for |
| --- | --- | --- |
| Local and release | Makefile, package scripts, hook configuration, validation and release pages, local run logs | Wrapper commands, timing output, skipped and repeated stages, offloaded runners, release exceptions |
| GitHub Actions | `.github/workflows/`; job and step logs, attempt history and uploaded artifacts in Actions or `gh run view` | Step durations, runner labels, job matrix, retries and exact revision |
| GitLab CI | `.gitlab-ci.yml` and includes; pipeline job details, traces and artifacts | Queued versus running time, stage overlap, retry attempts and revision |
| Other CI | Workflow definition plus build history, console output and test artifacts | The same trigger, revision, runner, timings and retry facts |
| JS test runners | Runner config; existing JSON, JUnit or browser reports (e.g. Vitest or Playwright) | Per-file/suite durations where recorded, retry-only passes, project and worker overlap |
| Python / Go / Rust | Existing pytest duration or JUnit output, `go test -json` output, Cargo/nextest logs or artifacts | Suite and package timings, cached results and retries; consult the configured runner before interpreting a field |

Search git for threshold changes and commands that stopped running. Read the
work item or incident before calling a limit increase noise: a larger intended
artifact and a raised limit to hide a regression are different findings.
