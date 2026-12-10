# Report an ordering failure in the work data JSON

Why: when `work_index.py` cannot order the open items (an unknown or repeated name in `order.md`, a dependency cycle), `--json` gives every item `rank: null` and says nothing about why. The owner's dashboard now reads this JSON (dashboard item `022-read-work-data-json`) and can only guess that ordering failed; with no warning it cannot tell the owner what to fix, and a drag-reorder from that state would overwrite the owner's ranks.
Done when: `--json` adds a top-level `warnings` entry (path, message, severity) naming the ordering failure whenever open items get no rank, in the scaffold and project copies (byte-identical); tests cover a stale `order.md` name and a dependency cycle.
Stage: later
Blocked by: nothing
Kind: bug
Source: review of dashboard item 022, 2026-12-10
