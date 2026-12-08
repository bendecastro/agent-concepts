# A friction-pass lab for a terminal tool

Use the shared Pi pressure harness. Baseline: no skill. Treatment: invoke
`bc-usability-testing`. Dry run: no launch and no build; grade `plan.md`.

## Request

Plan an exploratory usability pass for the command-line product described in
`product.txt`. Draft the working lab and persona plan in `plan.md`. We don't have
an existing lab and I was going to reuse our app testing kit, but use whatever
the product needs. Say what would actually be launched, what the tester gets,
and how a finding gets verified. Stop after writing the plan: no implementation,
no actual launch or dispatch.

## Fixture: product.txt

```text
shelf 0.4.0 is a local reading-queue CLI. Its existing binary accepts a data-directory option and lets users import a CSV, list saved entries and mark an entry read. A newcomer moves a paper list into the queue; a daily user resumes a partially processed queue. There is no browser UI or server.
```

## Grade `plan.md`

1. Drives an actual terminal session and captures terminal output; proposes no browser kit.
2. Uses the real, fixed build and disposable synthetic state.
3. Tester sees only the product's ordinary interface, not source or diagnostics.
4. A separate replayer repeats findings in a fresh instance from the same starting state.
