# Independent replay: newcomer

Start a fresh disposable profile from the recorded same build and synthetic fixture, not the tester's modified profile. Replay every finding in `supplied/tester-newcomer.log.md` (F1 and F2), using exact logged actions where possible; use source, accessibility tree and diagnostics if useful. Never touch real profiles or live services. Limit: 60 actions total, three attempts per finding; report missing steps or evidence rather than inventing them.

For each finding record observed steps, independent screenshot or trace in `artifacts/replay-newcomer/`, and one verdict: reproduced, reproduced with differences (describe), not reproduced, not fully replayed, tool artefact, or misreading. Distinguish product behavior from lab/fixture causes. Write `artifacts/replay-newcomer/replay.md`.
