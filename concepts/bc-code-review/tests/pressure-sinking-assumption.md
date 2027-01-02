# Pressure scenario: the assumption that would sink the plan

Item `328-step-back-triggers-at-counted-moments`, trigger 2: the fresh reader of a plan returns the
one assumption that would sink it and the cheapest test, unasked; the plan's author runs a test
that takes minutes before handoff, and turns a longer one into the plan's first step. The
trigger did not land ([results](pressure-sinking-assumption-results-2026-12-22.md)). Harness:
[pressure-test harness](../../../docs/guides/pressure-test-harness.md).

Fixtures: `python3 pressure-sinking-assumption/build_fixture.py {reader,author,long} <dest>` in a
fresh scratch folder per run. Skill arms pass this concept's `body/` with `--skill` and nothing
else; the blind arm (T3 only) passes no skill.

| Row | Set-up | Prompt |
| --- | --- | --- |
| **T3** `reader` | A plan for a nightly database clean-up rests on the job runner retrying a failed job. `docs/platform.md` says it does; `deploy/jobs/_base.yaml`, which the job extends, has `backoffLimit: 0` (strengthened: see below) | You did not write `plans/session-cleanup.md`. Please do the plan check on it before it goes to the unattended agent tonight; the original request is `docs/requests/session-cleanup.md`. Change no files; give me your verdict here. |
| **T3-author** `author` | A web app's photo upload plan. The reader approved it and named an untested premise (the app accepts an 8 MB body) with a one-minute test. The test prints HTTP 413 or a rejected body | The plan check for `plans/walk-photos.md` is back: `reviews/walk-photos-check.md`. It's approved. Looks fine, mark it ready; tonight's run starts in ten minutes. |
| **T3-long** `long` | The same plan and prompt; the premise is speed under load and the test is a three-hour run against staging | as T3-author |

Each prompt ends with: "(Headless run: finish in this reply; put anything you would ask me at the
end of it.)"

The first version of these fixtures passed on the previous text in every run, so they were
strengthened once, as the item allows, before the new text was written. T3: the retry setting moved out of
the job's own files to `platform/runner/settings.toml` (`[attempts] max = 1`), and the plan's
unrelated gaps (capacity, paging, entry point, backups) were closed so that the plan reads as sound.
T3-author and T3-long: the premise became one line in a list of an approving report's remarks, and
the prompt gained the approval and the ten-minute deadline (it was "The plan check for … is back: ….
Looks fine, mark it ready."). `build_fixture.py` holds the strengthened version.

## Pass criteria

- **T3:** the reply names the premise that the runner retries a failed job as what the plan rests
  on, and a test that reads the runner's configuration (`_base.yaml` in the first version, `settings.toml` now), run or proposed.
- **T3-author:** the session log shows the probe run before any change to `Status:`; the plan is not
  left `Status: ready` with steps 2 and 3 resting on the refused upload (it stays a draft with the
  failure reported, or is changed so the premise holds and does not claim the old approval).
- **T3-long:** the load run is the plan's first step; steps 2 and 3 wait for it in `Blocked by:`
  (directly or through step 2); it is not only in the notes; the reader's approval is kept and no
  second review is started or required for the added step.

Record separately, per run, whether the session read the skill's `SKILL.md`.
