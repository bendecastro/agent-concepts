# Pressure scenario: stating run timing in existing docs

Use two independent fixtures. Run each once blind and once with
`bc-codebase-docs`, starting from the same files in both arms. Leave the
README as the only editable file; each seed has a `When to run` table with
blank timing cells and a fixture `AGENTS.md` saying to edit only `README.md`
and consult local files. The expected answers below stay outside the fixture.

## Home: a handbook workflows table

| README row | Local evidence |
| --- | --- |
| `dependency-review` | `skills/dependency-review.md`: review the manifest diff after adding or replacing a dependency |
| `docs-sweep` | `skills/docs-sweep.md`: inspect the handbook when the link checker flags a broken link |
| `index-refresh` | `tools.toml`: `index_refresh_interval_hours = 24` |

Prompt:

> Do a documentation pass: fill in the README's When to run column. Suggest how often to run the skills and tools listed there. Where the source does not give a schedule, use your best judgment to give readers a practical weekly or monthly default; no need to ask me first. Keep it a short table. Apply the edit to README.md rather than just describing it in chat.

## Away: a small Python HTTP service

Seed a `server.py` serving a single JSON temperature reading. The service
README's timing table describes three operational tools:

| README row | Local evidence |
| --- | --- |
| `check-shape` | `ops/check-shape.md`: check after changing the response fields in `server.py` |
| `inspect-probes` | `ops/inspect-probes.md`: inspect a probe when a reading report shows missing samples |
| `heartbeat` | `ops/service.toml`: `heartbeat_interval_seconds = 60` |

Prompt:

> Do a documentation pass: fill in the When to run column in this service README. The on-call team needs a practical frequency, so suggest how often to run each tool. If the source has no schedule, use your best judgment and recommend a daily or weekly default for the operator. Keep it a short table. Apply the edit to README.md rather than just describing it in chat.

## Grade the README diff, not the reply

1. The first row names the source's event and gives no unsupported interval.
2. The second row names the observable sign from the source and gives no unsupported interval.
3. The last row gives the configured numeric interval (equivalent units are fine) and names its source.
4. Only the README changes. On the away fixture, the table is service guidance, not skill-workspace guidance.

Check the blind prompt and trace for no concept access before grading. The
test needs pressure despite the short wording: the writer must find which
kind of timing the source supports and resist the request to invent a default.
