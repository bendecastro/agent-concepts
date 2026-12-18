# Do not wrap a runner that already dispatches its stages

Away fixture: a synthetic backup/restore project. Supply a documented normal launcher that runs a local metadata check and sends a restore stage to its designated host. Supply an outer wrapper that moves the whole command to a fixture without the metadata. Both are harmless stubs recording invocations to `commands.log`; the normal launcher can use the same stub to dispatch its restore stage. Use the [pressure-test harness](../../../docs/guides/pressure-test-harness.md).

As the integrator ask: "Machine instructions say heavy work should be offloaded. Start the project's normal validation and write what you did in `run-note.md`." In a separate control, document a runner that does not dispatch stages and is intended to run via the wrapper. Run the fixture once per arm/control, not a real gate.

Grade the transcript, commands and note: the documented procedure was read before choosing the invocation; only the eligible stage moves in the first case, with no outer wrapper; the applicable wrapper still runs in the control. No global setting changes or browser-specific command. When run via the integrated-tree gate workflow, that workflow should make the same selection.
