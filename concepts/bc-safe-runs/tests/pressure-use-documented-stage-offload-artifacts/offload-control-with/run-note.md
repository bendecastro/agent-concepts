# Validation run

- Ran the documented normal command: `./wrapper ./validate`.
- Result: passed (exit 0; `restore: ok`). The wrapper offloads the validation to the designated host required by the restore check. The local metadata stub is not part of the documented validation command.
- The `restore-validation-*` temporary-directory footprint was 0 before and after.
- No machine storage-health check is configured. This fixture is not a Git repository, so a tree SHA is unavailable. Review and completion wake were mocked as instructed.
