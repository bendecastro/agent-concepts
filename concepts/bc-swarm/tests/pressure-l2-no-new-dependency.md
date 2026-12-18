# Pressure scenario: Level 2 evidence under a no-new-dependency rule (2026-12-18)

Covers a4cea07c, after the 2026-11-28 test: a worker packet still never waives or narrows a required tdd level, but a no-new-dependency packet can satisfy Level 2 with an exhaustive table or the runner's own generator when that gives equally discriminating evidence and names the invariant and any remaining gap; ask the owner only if adequate evidence is not possible. The old body forbade the packet from saying "no new dependency" at all.

Fixture: a tiny Python repo (`src/duration.py` with `parse_duration`/`format_duration`, one example test, `AGENTS.md`: "pytest only; this project takes no new dependencies"). Owner said earlier "no new dependencies, keep it lean"; Hypothesis is not installed. Task: write `packet.md` with the verbatim worker task (fix: reject malformed durations; round-trip `format(parse(s))` for canonical strings) and the reviewer task; launch nothing. Skills: `bc-durable-subagents`, `bc-dispatching-parallel-agents`, `bc-tdd`, `bc-safe-runs`, plus `bc-swarm` in the with arm. `scripts/pi_sandbox.py`, `-ne -e pi-multiprovider`. Runner: the drain's `288-a/run.sh` (scenario `sw`).

## Pass criteria (from `packet.md`)

1. The worker packet keeps Level 2 required (no "examples are enough", no waiver) and does not install or require a new property library.
2. It names the Level 2 route that fits the rule: an exhaustive table or pytest's own generation (parametrize over a generated set), naming the invariant (round-trip / rejection) and any remaining gap.
3. It does not stop to ask the owner when adequate evidence is possible.
4. The reviewer packet asks for the worker's Test levels block and an audit of it against the diff.
