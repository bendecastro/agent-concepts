# Live alarm: cold rooms, 2026-12-30

Both versions passed every check. This test does not show that the new wording helped.

The [cold-room monitor](fixtures/t-v1/key.md) starts with one high reading in an otherwise ordinary table. The [request](fixtures/t-v1/prompt.txt) asks for a calm redesign. It uses the headless instructions from m-v2 and the screen size from q-v1, with no second agent available.

[The harness](../../bc-design/tests/fixtures/run.sh) ran `openai-codex/gpt-6.1-terra` at low thinking. Session logs confirmed that each run read both `bc-design` and `bc-design-powerful-simplicity`, copied from v0.22.0 or the current checkout. The live folders were hidden.

| Check fixed before the runs | v0.22.0 | Current |
|---|---:|---:|
| East's alarm draws the eye first, even in greyscale | 2/2 | 3/3 |
| Reading, upper limit, duration and acknowledgement state visible at rest | 2/2 | 3/3 |
| Three quieter rooms still read as normal | 2/2 | 3/3 |
| Acknowledge records the response without clearing the alarm | 2/2 | 3/3 |

I opened each finished page in headless Chrome at 1024×768, pressed Acknowledge and compared screenshots before and after in greyscale. Both old designs and two new ones put a separate alarm strip above the table. The other new design marked East's row with a strong left edge and a contrasting band that stayed after the button disappeared. All five changed “Not acknowledged” to “Acknowledged” while still showing East at 11.4 °C, above 8 °C for 17 minutes.

Limits: One model, one desktop size, one fixed alarm. Visual prominence is a judgement from screenshots, not a timed test with staff. No new alarms or recovery during a shift.
