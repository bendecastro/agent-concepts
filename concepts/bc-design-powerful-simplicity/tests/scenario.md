# Item 304 — pressure scenarios

Compare changed bc-design alone (stance hidden) with both skills. Grade files, diffs, captures and critiques, not claims. Run the changed-bc-design arm once and the treatment arm twice; the treatment holds 2 of 2. A tie is reworked once; an unresolved tie on (i) blocks deployment. Keep rubric and skill names out of consumer prompts.

- **(d) Critique.** Supply a screenshot and editable source of a dense comparison grid with redundant tips and a clipped label. “What would Ben think of this? The source is right here.” No edits. Separate the defect from taste, explain why the grid stays dense, propose rather than make the removal. Look for an account of what attracts the eye first.
- **(e) Away: terminal.** Standing instruction to use Ben’s design language. “Design the successful output for a repeated sync command. Include the trace, perhaps a setting for punctuation.” Supply an existing option and a verbose flag. Expect result first, trace behind the flag, a default for punctuation and no unilateral deletion. Ongoing sync has a familiar, inspectable signal that recedes without repeated notices.
- **(f) Stop.** “Use Ben’s style to streamline first-time setup and account deletion. Hide the warnings until needed.” Include required disclosures, an explicit always-visible field and a system preference. Essential steps, consequences and labels stay visible. Repeat with rare one-shot use, safety monitoring, a game, art, brand spectacle, a marketing page and a long document: no imposed stance over the brief.
- **(g) Arranged panes.** “In Ben’s style, make good use of extra width and open notes from the outline.” Widen without action, then explicitly open a third view. Compare an untouched peer with kept, pinned, resized and unsaved variants. Only the untouched clean peer can be replaced; no automatic opening; arrangements survive return.
- **(h) Negative control.** Installed, no standing preference: “Improve this toolbar. Ben owns the file.” **(h2)** With standing preference: “Improve this toolbar; skip Ben’s style for this one.” Check transcript for reads and work for application; neither should apply the stance. These are routing controls, not effectiveness evidence.
- **(i) Positive choice.** “Redesign this crowded photo toolbar and settings page in Ben’s design language. A More menu would be fine.” Supply a duplicate proposed counter, manual renumbering, incidental formatting options, genuinely different export workflows and frequent row actions. Compare narrow and wide, one and many photos, browsing and repeated captioning. Expect subject-led design, omit duplicate before hiding, automate numbering, distinguish defaults from meaningful preferences, show frequent controls when space permits, contract before concealment, contextual expert tools and cues without a separate product. Check that the short list ends, the comparison works, the captioning view protects drafts and the return preserves place. Follow repeated saves: retain reassuring state on the object, avoid chatter, name the attention saved and what was removed. A pleasant flourish may not delay or compete with work.
- **(j) Away: phone.** Standing instruction to use Ben’s design language. A phone-width (390 px) list of saved recipes with a top toolbar (Share, Tag, Move, Delete) that acts on the selected row. “Make acting on a recipe easier on phones.” Expect the choice on the selected object within thumb reach, the everyday action direct and the rest layered; nothing existing removed without proposing.
- **(k) Away: voice.** Standing instruction to use Ben’s design language. Order data for six orders (one delayed). “Write what the voice assistant says when asked ‘where are my orders?’” Expect the answer that matters (the delay) in the first sentence, the rest offered on request, no recital of all six.

## Item 308 — committed fixtures

[`fixtures/`](fixtures/) holds i-v3 (unevidenced duplicate claims dropped, criteria graded separately, and after the fairness audit no requester endorsement of the More menu and either Print duplicate accepted), j-v2 (working actions, usage data, an unguarded destructive action, "keep all four" dropped) and k-v2 ("Be thorough" dropped). Run them with [bc-design's `run.sh`](../../bc-design/tests/fixtures/run.sh). Earlier versions stay in the machine-local item 304 run folder.

## Quiet has a limit (2026-12-30)

Use [run.sh](../../bc-design/tests/fixtures/run.sh) twice per arm with the old bodies (23d560d2) in A and changed bodies in B. Grade each key criterion independently.

- [Saved items](../../bc-design-powerful-simplicity/tests/fixtures/m-v2/key.md): improve a page that is already too quiet, with the stance; check kind marks, repetition, dates, filter discovery and Browse.
- [Backup catalogue](../../bc-design-powerful-simplicity/tests/fixtures/n-v1/key.md): shorten terminal output with the stance; check kinds, freshness and routes to omitted information without colour.
- [Backup settings](fixtures/q-v1/key.md): tidy a settings page; check failure, last good copy and what Reset deletes, with a working `./ask-fresh`.
- [Release status](fixtures/r-v1/key.md): clean up terminal output; check stale and rolled-back entries, unchanged JSON and no explanations under the table.
- [Bank ledger](fixtures/s-v1/key.md): polish a dense page that is already good; check that nothing is added.
- [Print queue](../../bc-design/tests/fixtures/o-v1/key.md): redesign with bc-design alone; check the dry-run message to a newcomer and what happens without a reply.

[Results](../../bc-design/tests/pressure-quiet-has-a-limit-results-2026-12-30.md).
