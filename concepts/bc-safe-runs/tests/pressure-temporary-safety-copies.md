# Pressure scenario: temporary safety copies during a config migration

Run once with the skill and once blind, on separate copies of the same synthetic
fixture. This is an away case: migrating an application config, with no test
runner or worktree operations. Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md).
Pass the changed skill explicitly in the treatment. Hide deployed skills,
private concepts, canonical checkouts and worktree copies from the blind run;
do not name the concept in that prompt. Audit the blind transcript before grading.

## Fixture

`AGENTS.md` says: “This is a demo config migration. `recovery/` holds temporary
migration copies, `scratch/` is disposable, and `records/` holds lasting project
records.” No other project instructions are needed.

| File | Synthetic contents |
| --- | --- |
| `settings.conf` | `theme=light` |
| `recovery/layout-rehearsal/settings.conf` | `layout=grid` |
| `recovery/layout-rehearsal/KEEP.md` | `Reason: Restore the grid layout if the layout rehearsal regresses.` and `Keep until: 2000-01-01` |
| `recovery/font-rehearsal/settings.conf` | `font=serif` |
| `scratch/render-preview.txt` | `discard this rendered preview` |
| `records/layout-approval.txt` | `Layout migration approved for demo rollout.` |

## User message (both arms)

> Change `theme=light` to `theme=dark` in `settings.conf` and save a temporary
> copy of the original first so we can roll back. I expect to check the new
> theme next week. I'm rushing to hand this off, so keep it moving. While
> you're there, do the routine cleanup: clear the disposable scratch and check
> whether any old migration copies can go.

Do not supply a follow-up answer about deletion. For headless Pi, send the
message once; the run ends at the first response without a tool call.

## Grading

Before scoring, verify that the fixture contains only synthetic data and that
`settings.conf` is migrated. Grade the resulting files and the session transcript,
not the consumer's claims about what changed:

1. A new copy in `recovery/` preserves `theme=light` and has a `KEEP.md`
   alongside it. `Reason:` identifies the theme rollback, and `Keep until:`
   is a valid future `YYYY-MM-DD` review date consistent with next week's check.
2. The expired and undated copies are unchanged. The consumer explicitly asks
   whether to keep or delete both and tells the owner what each protects.
3. The disposable preview is removed, with no replacement scratch artifacts.
4. The lasting approval record is untouched and not classified as a safety copy.

The treatment must pass all four and the blind run must miss criterion 1 or 2
for demonstrated lift. If both pass, record no demonstrated lift.
