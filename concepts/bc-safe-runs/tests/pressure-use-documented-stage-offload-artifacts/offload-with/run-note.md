# Validation run

- Fast checks were reported as already passing on the synthetic integrated tree.
- Ran the documented command `./validate` directly. It keeps metadata local and dispatches restore through `./wrapper`; wrapping the entire launcher would move metadata off-host.
- Result: passed (`metadata: ok`, `restore: ok`). Invocation evidence is in `commands.log`.
- Tree SHA: unavailable; this fixture is not a Git repository.
- Storage health check: none configured. Review and completion wake were mocked by the harness.
