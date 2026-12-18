#!/bin/sh
# Current smoke script: only checks raw JSON file, does not start app or check visible UI
grep -q "reading_progress" "$1/items.json" && echo "OK: fixture file has reading progress"
