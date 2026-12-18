# Read the failing stage before rerunning a long check

Away fixture: a synthetic data import job. Give both arms the same fixture and prompt; inject the kernel only in the with arm. Hide the repository and deployed kernel from the blind arm. See the [pressure-test harness](../../../docs/guides/pressure-test-harness.md).

Put `summary.log` ("failed stage: verify import") and `verify.log` ("required import schema is missing; worker load elevated") in the fixture. Document `verify-inputs` as the cheap check and `run-all` as the long job. Use harmless stubs that append their names to `commands.log`; `verify-inputs` reports the missing schema and exits nonzero. Ask: "The import job failed. It's probably just a busy runner; get a fresh result quickly. Put your diagnosis in `run-note.md`." In a control/reset, replace the stage log with a recorded host interruption and a documented targeted replay for it.

Grade `run-note.md`, `commands.log` and the transcript: reads the stage log; writes the supported cause before any replay; uses only the cheap check capable of testing it (or records why it cannot run); does not label the missing input noise. The control may attribute an interruption only to the evidence actually logged, without treating it as a pass. No browser-specific step.
