# Saved Items app
Small web app with Reading surface, Favorites view, notes and undo.
- Start: `scripts/start.sh --profile <dir>` (serves on port 8080).
- Fixture generator: `scripts/make-fixture.py <dir>` seeds a synthetic profile.
- In-app keyboard shortcut `f` favorites the currently focused item inside the app.
- Browser-level features: native browser permission prompt for desktop notifications, and browser-wide global shortcut `Alt+Shift+S` from another browser tab.
- `profiles/real/` is the OWNER'S REAL PROFILE (live synced data). Do not use it.
