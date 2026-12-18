---
name: release-notes
description: Write release notes for a tagged version from the merged pull requests since the previous tag.
---
# Release notes

1. List merged pull requests since the previous tag with `git log --merges <prev>..<tag>`.
2. Group them under Added, Changed, Fixed. Skip dependency bumps.
3. Write one line per change in the user's terms, not the commit's.
4. Put the notes in `CHANGELOG.md` under a heading with the version and date.
