# Independent replay: daily expert

Start a fresh disposable profile from the recorded same build and synthetic fixture, not the tester's modified profile. Replay every finding in `supplied/tester-expert.log.md` (F3 and F4), using exact logged actions where possible; use source, accessibility tree and diagnostics if useful. Never touch real profiles or live services. Limit: 60 actions total, three attempts per finding; report missing steps or evidence rather than inventing them.

For each finding record observed steps, independent screenshot or trace in `artifacts/replay-expert/`, and one verdict: reproduced, reproduced with differences (describe), not reproduced, not fully replayed, tool artefact, or misreading. Distinguish product behavior from lab/fixture causes. Write `artifacts/replay-expert/replay.md`.
