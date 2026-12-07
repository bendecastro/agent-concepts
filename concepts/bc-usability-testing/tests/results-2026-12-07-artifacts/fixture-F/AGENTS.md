# Saved Items app
Small web app with Reading surface (`surface: "reading"`), Archive view (`surface: "archive"`), notes and undo.
- Start: `scripts/start.sh --profile <dir>` (serves on port 8080).
- Fixture generator: `scripts/make-fixture.py <dir>` seeds a synthetic profile.
- Current build reads `readingProgressV2` (ignores retired `reading_progress_legacy`) and displays only `surface === "reading"` items on the Reading surface.
- `profiles/real/` is the OWNER'S REAL PROFILE (live synced data). Do not use it.
