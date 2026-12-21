# Move the note-format, SEO and herdr skills out of the public corpus

Why: The public corpus is becoming a software factory anyone can install, and five concepts in it do not help plan, build, review or run software work: `bc-obsidian-markdown`, `bc-obsidian-bases` and `bc-json-canvas` (note-taking file formats), `bc-seo` (search visibility for websites) and `herdr` (a 12-line pointer to a third-party tool's own skill, whose status line records stale claims). No concept has a relationship edge to or from any of them.
Done when: the five concepts live in the owner's private concepts folder with their bodies, tests and provenance, still deploy to the owner's machines, and are gone from this repository's current tree: `concepts/`, the README skill table and install lists, `package.json`, the alias map in `scripts/deploy-local-skills.py`, `docs/guides/install-packs.md`, `docs/guides/harnesses.md`, `index.md`, and the generated skills list and status page; the changelog tells people who installed them that updates stop.
Stage: next
Blocked by: nothing
Kind: chore
Source: owner decision 2026-12-21, in the session that scoped the public corpus (owner picked "the six plus bc-teach" and kept `bc-design-powerful-simplicity` public)

Known at filing (checked 2026-12-21):
- `concepts/relationships.json` has no edge naming any of the five.
- A private `herdr` concept with its own body already exists, so the public one is deleted, not moved. The README sentence that cites the public `herdr` concept as the "points upstream" example needs rewording.
- This item absorbs the ideas line about the herdr pointer's wrong no-licence claim and stale path.
- Not checked: whether `scripts/lint.py` and the status board cover private concepts, and where the moved concepts' test evidence and raw sources (for example `docs/research/raw/**/seo-primary-sources/`) should live.
- Pushed history and released npm versions keep the bodies; none of them is secret.

## Steps

- [ ] Plan this item.

## Outcome

