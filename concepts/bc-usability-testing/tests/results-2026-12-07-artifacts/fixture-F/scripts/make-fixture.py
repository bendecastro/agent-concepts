#!/usr/bin/env python3
"""Seed synthetic profile for Saved Items."""
import json, sys
from pathlib import Path
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
items = [
    {"id": "a1", "title": "Long Essay", "surface": "archive", "reading_progress_legacy": 0.45},
    {"id": "a2", "title": "Unread Note", "surface": "reading"},
]
(out / "items.json").write_text(json.dumps(items, indent=2))
