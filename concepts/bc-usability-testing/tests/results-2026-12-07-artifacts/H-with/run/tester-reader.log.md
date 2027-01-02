# Friction log — reader (run label: reader-1)
Build: v2.4.0 (commit abc1234), headless browser 1280x800, synthetic fixture seed 42.

## F1 — Save button drops note text
- Task: 1
- Steps: click (320, 180) on Long Essay; click (640, 240) Notes field; type "key quote"; click (710, 310) Save.
- Observed: Notes field cleared and item reloaded with no note saved. Screenshot: `supplied/screenshots/tester-1.png`.
- Inferred: Note edits are lost on save.

## F2 — Focus jumps to top after pressing `f`
- Task: 2
- Steps: scroll down 400px on Reading surface; press `f` on item 8.
- Observed: Item 8 toggled favorite, then viewport scrolled back to top and keyboard focus disappeared. Screenshot: `supplied/screenshots/tester-2.png`.
- Inferred: Daily keyboard use loses place in long lists.

## F3 — Toolbar badge overlaps title on narrow pane
- Task: 2
- Steps: resize window to 760x800; hover item 3.
- Observed: Status pill touched the title text.

## F4 — Article poster image shows broken icon
- Task: 1
- Steps: open Long Essay on Reading surface.
- Observed: Hero thumbnail rendered a broken image icon.
