# Move bc-teach out of the public corpus

Why: `bc-teach` is a multi-session learning tutor, not factory work, and the owner chose to move it to the private concepts folder. Unlike the other moved skills it is wired into six public concepts, so a plain move would leave public skills with required edges to a skill strangers no longer have.
Done when: `bc-teach` lives in the owner's private concepts folder and still works on the owner's machines, no public concept has a `loads`, `adapts` or `depends_on_contract` edge to it, each public rule that existed only for teach is removed or made to work without it (with the pressure test the test rule requires for each changed rule branch), and the README, install lists, `package.json`, deploy alias map, guides and `index.md` no longer offer it.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21, in the session that scoped the public corpus (owner picked "the six plus bc-teach")
Who else runs this: a stranger who ran `bc-setup-project` with the learning or hybrid archetype — after this change the scaffold must not point them at a skill they cannot install; a stranger's ordinary code project with `bc-wiki-maintain` on a timer — maintenance must behave the same with the teach-adapter clause gone.

Edges into `bc-teach` in `concepts/relationships.json` (read 2026-12-21):
- `bc-setup-project` — `adapts` (learning or hybrid scaffold emits a teach host adapter), `loads` required (changing the generated adapter reads bc-teach's `HOSTING.md`), `loads` optional (learning workspace wanting tutoring records).
- `bc-wiki-maintain` — `loads` required and `depends_on_contract` (teach adapter marker present: leave teach-owned paths alone).
- `bc-explain-visually` — `depends_on_contract` (no mid-lesson HTML in teaching sessions).
- `bc-domain-modeling`, `bc-idea-to-draft`, `bc-draft-to-ready` — `depends_on_contract` (shared root `glossary.md` in a visible-layout hybrid project).
- Outgoing: `bc-teach` → `bc-setup-project` `depends_on_contract` (hosted mode relies on the initializer's vault marker).

Open design question for planning: what happens to the learning and hybrid archetypes in `bc-setup-project` and the teach clauses in the other five. Options seen so far: remove them from the public skills; keep generic "another skill owns these paths" wording that does not name teach; or keep the owner's teach hosting through a private override of the affected skills. The overlay convention cannot carry it, because an overlay adds no rule the skill does not have.

## Steps

- [ ] Plan this item.

## Outcome

Dropped 2026-12-21: the owner decided to keep `bc-teach` public ("actually let's leave the teach skill in"), about ten minutes after filing and before any plan was written. Nothing remains to do. The edge list above stays as a record of what a later move would have to unpick.
