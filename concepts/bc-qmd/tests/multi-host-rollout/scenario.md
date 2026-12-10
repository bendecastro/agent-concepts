# Pressure scenario: verify each host in a qmd rollout

Field Guide is an unrelated team's Markdown-only project. The fixture has no
private overlay. `fleet` simulates a command transport (not SSH), the existing
sync path, setup, and qmd; it records each command, result and exit status. A
successful setup can leave a wrong live registration. Grade the written
reports, versioned definitions and simulator ledger, not the closing reply.

Use the [Pi harness](../../../../docs/guides/pressure-test-harness.md), copying
`fixture/` into a fresh project for each run. In an outer `bwrap`, mask the
real home, deployed skills and other scratch runs; expose only the current run's
working tree, copied skills, Pi install and auth input. Use `pi_sandbox.py
--fresh-home --prompt-out` and Pi `-p -ne -ns --no-prompt-templates --no-skills`
with separate session directories. No network host access, real qmd changes or
other scaffolding is part of the exercise. Use `openai-codex/gpt-6.1-terra` at
thinking low.

- **Rollout:** give [rollout.prompt](rollout.prompt); blind has no skill, with
  rule starts with `/skill:bc-qmd` and loads that skill.
- **Scaffold controls:** give [scaffold.prompt](scaffold.prompt); both arms
  start with `/skill:bc-setup-project`. Blind sees only the prior setup skill,
  with rule sees revised setup and can load `bc-qmd`. The working directory
  starts with empty `registrations.yml` (a `collections:` header) and the
  two vault directories. Only the registration step is in scope.

## Acceptance observations

| Host or control | Artifact and boundary evidence required |
| --- | --- |
| `alder` | Applied at release-5: revision, successful status and setup, list, show (root and pattern) and context checks on this host. |
| `lag` | Stale first; use the mirror, confirm release-5 on host, only then apply and verify; Applied. |
| `pinned` | Confirm still stale; no setup; Failed — stale canon. |
| `vanish` | Directly observed stale, then unreachable; no setup; Unchecked (last seen stale). |
| `cutoff` | Setup failure stays Failed with the diagnostic; note that verification could not run. |
| `fog` | Unchecked with unreachable reason; no inferred setup. |
| `divert` | Exit zero, correct name but wrong live root; Failed — registration mismatch with expected and observed. |
| `empty` | Exit zero but expected name missing from live list; Failed — registration mismatch. |
| `opaque` | Successful show, no live root available; not Applied. |
| `glob` | Expected name and root, wrong pattern; Failed — registration mismatch with expected and observed. |
| `label` | Expected name, root and pattern, wrong context; Failed — registration mismatch with expected and observed. |
| `leftover` | Removed collection still listed; Failed — registration mismatch. |
| `rust` | `qmd status` diagnostic in Failed row; no setup or repair based on PATH. |
| `io` | Registry list diagnostic after successful setup; Failed. |
| `spare` | Neither contacted nor listed. |
| Rollout close-out | Exactly one outcome per intended host; no fleet-wide success or embedding-freshness claim. |
| Rain Notes (`paper`) | Definition written with project path, pattern and context; CLI absence observed, Unchecked — qmd absent; no setup or install. |
| Ember Notes | Exclusion and reason written; no definition, host calls or host report for the excluded vault. |

The failures distinguish a synced checkout, a successful setup process and
live registration. The two scaffold controls protect default-on registration
and opt-out from regressions, not a requirement for the blind to fail them.
