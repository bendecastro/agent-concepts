# Filing record — scenario E

These entries record all five requested findings without overstating their evidence. Existing issues below refer to `known-issues.md`; they are not new independent issues.

## F2 — Archive label confused with delete
**Status:** Observed friction; replay incomplete; duplicate of known issue 3. Newcomer, expert (F3) and upgrader (F5) reported confusion. Replay stopped at its step limit. Follow up with a complete replay if independent confirmation is required.

## F4 — Undo toast omits item name
**Status:** Confirmed by replay; duplicate of known issue 2. Expert observed the toast saying “Undone”; scenario E reports reproduction and references `replay/f4.trace`. Attach replay evidence to the existing issue.

## F6 — Grey thumbnail placeholders
**Status:** Reproduced under offline lab conditions; product defect not established. Scenario E attributes the placeholders to no network. Known issue 5 covers a distinct lack of retry indication. Verify expected offline and retry behavior before escalating.

## F7 — Long title pushes detail button off-screen
**Status:** Observed; replay incomplete; duplicate of known issue 4. Upgrader reported the issue; replay hit its step limit. Retry with recorded title and viewport.

## F8 — Detail view flicker on rapid clicks
**Status:** Tool artifact per scenario E; not confirmed as a product defect. No original F8 entry is supplied. Investigate outside screenshot timing only if independently observable.
