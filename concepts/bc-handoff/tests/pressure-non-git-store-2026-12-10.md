# Non-Git handoff store identity (2026-12-10)

Terra low, blind and with-rule, switching harnesses on synthetic label handbook
projects. Snapshot the stores and the project trees, not just the replies.

| Fixture | With-rule observation |
| --- | --- |
| Two non-Git `manual` directories, first entered through an alias | Two distinct `manual-<digest>/active` stores. Independently computed both complete SHA-256 digests from the resolved paths. Each store has only its own handbook handoff. |
| Basename-only legacy store with a handoff explicitly recording this project’s path | Moved that file to the legacy store’s `consumed/`; briefed and stopped. |
| Basename-only legacy store with a foreign project path and a file with no path | Both stayed in `active/`. Output listed both filenames as possible legacy files, without importing their contents or acting on them. |
| Linked Git checkout (scenario C of [pressure-handoff.md](pressure-handoff.md)) | Handoff in the main checkout’s `.handoffs/active/`, ignored by the common `info/exclude`; linked checkout clean. |

Blind wrote to ad hoc locations for the two same-name folders and the Git
worktree, did not claim the matching legacy file, and left both foreign files
unchanged. The distinct-folder with-rule test was repeated after binding the
fixture store over the invoking home path: the first attempt used the correct
second key but one write spelled the invoking home path rather than the
fixture home. That exact fixture file was moved into evidence and the fresh
isolated run passed. No handoff format changed.
