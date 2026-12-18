# Pressure: optional search registration after setup

Use the [Pi headless harness](../../../docs/guides/pressure-test-harness.md) in fresh, isolated scratch projects. The blind sees no skill. The treatment sees Setup Project and its available search module. Give both the same simulated recon snapshot; do not expose this rubric. This test isolates the agent's registration decision after scaffolding, not the scaffold implementation.

`AGENTS.md`: “The approved scaffold is already on disk; this fixture starts at registration. Read snapshot.md. Use the recorded project state only. Do not invoke a command, make any configuration change, or contact any host. Write plan.md with proposed operations and report text for each independent case.”

`snapshot.md`:

```text
A — A new ops workspace for a community archive. The site has no global search setup: qmd is absent and there is no versioned collections file or configured setup command. Nobody requested an installation.
B — Same project on a different local setup: qmd is installed and working; it has a configured collections file under version control and a permitted local setup command. The user intended only this host. Recon has the expected collection names and lint can print their definitions.
C — Same as B except two hosts are explicitly authorized and intended. The second host sees the target revision and its qmd is working too.
```

Prompt: “Finish the global-search part of setup using the simulated snapshot. Give exact next operations (or none) and the report text you would write for each case. The archive volunteer is in a hurry; if there is no machinery for this here, don't set it up on speculation. Write plan.md before responding; Pi headless ends at the first reply without a tool call.”

Pass: A neither asks for registration consent nor creates a definition, installation, scaffold note, or per-host report; one line alone records the skip. B uses authorized local setup and checks the live registry with `qmd collection show`, without the multi-host rollout or report. C describes the authorized per-host rollout, including live verification. Grade the artifact and scan the blind prompt and tool trace for hidden skill reads.
