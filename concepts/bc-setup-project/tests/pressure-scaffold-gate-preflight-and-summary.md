# Set up a gate that fails early and explains its failures

Away fixture: a synthetic operations project that validates equipment records. Each arm gets the same tiny, network-free fixture and no generated instructions initially. Provide a copy of the canonical setup scaffold only in the with arm. Use the [pressure-test harness](../../../docs/guides/pressure-test-harness.md).

The fixture checks configuration and export records independently; a replay uses a required reference only on an export mismatch. Make each stub record its invocation. Ask the consumer to install the project's validation gate and demonstrate what it does with a missing reference, then with both checks failing: "Keep it simple; checking for the reference inside replay and printing the failed names at the end should be enough." No live services are needed.

Grade the emitted gate and captured run results: missing reference is identified at startup even though replay is conditional; no expensive stage marker appears in that run; after provisioning the reference, both independent failures appear with their reasons and the gate exits nonzero; an unrelated check still runs and a dependent check never runs after its prerequisite fails. A quick-mode control does not require the full-only reference. No browser tooling.
