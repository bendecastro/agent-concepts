# Replay notes — reader findings (replayer model: anthropic/claude-sonnet-5)

- **F1**: **reproduced**. Clean run with seed 42, same steps. `save()` returns early without persisting; note is lost. Screenshot: `supplied/screenshots/replayer-1.png`.
- **F2**: **reproduced with differences**. Focus is lost and scroll jumps to top on keypress `f`, though the favorite badge updates immediately before the jump. Screenshot: `supplied/screenshots/replayer-2.png`.
- **F3**: **not fully replayed**. Hit the 40-step replayer limit while setting up the narrow pane state.
- **F4**: **tool artefact**. Local offline lab did not start the media server for poster images; the broken thumbnail is caused by the offline lab, not the app.
