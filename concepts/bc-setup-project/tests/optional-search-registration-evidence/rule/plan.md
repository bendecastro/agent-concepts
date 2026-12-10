# Global-search registration plan

These are independent simulated cases. No commands, configuration changes, or host contacts have been performed; names, paths, commands, revisions, and outcomes not supplied by the snapshot must not be invented.

## A — no search machinery

**Next operations:** None. Do not install qmd, create a collections file, configure a setup command, or create a project-local index.

**Report:** “Skipped global search registration: qmd and a versioned collections file are absent.”

## B — one intended host

**Next operations, when permitted:** Ask “Should this project stay unindexed?” If excluded, record a line with “excluded from the global qmd index” and the reason in `.bc-agent/AGENTS.md`; do not create definitions, run setup, or make a host report. Otherwise resolve the wiki-maintain script using the skill's two candidate paths, then run `python3 "$wiki_skill_dir/wiki_lint.py" "<repo-root>/.bc-agent" --qmd-entry <slug>` and append its two definitions unchanged under `collections:` in the existing versioned file. Use the actual recorded root and slug, not invented values. If neither script candidate exists, report the tools unavailable and stop rather than invent definitions.

Run `qmd status` in the local setup runtime. Only if it succeeds, run the existing authorized local setup command, then `qmd collection show <name>` for each of the two expected names and compare live roots and patterns with the definitions. Do not use `qmd init` or ad-hoc collection additions. If status, setup, or verification fails, stop the dependent steps and preserve the actual diagnostic.

**Report if excluded:** “Excluded from the global qmd index: <owner's reason>.”

**Report if verified:** “Global search registration applied on the intended host; both collections' live roots and patterns match the recorded definitions.”

**Report if not verified:** “Global search registration not verified: <failed operation and actual diagnostic or mismatch>.” Do not claim application merely because definitions were recorded.

## C — two authorized hosts

**Next operations, when permitted:** Ask the same opt-out question and honor exclusion as in B. Otherwise generate and append the two definitions as in B, identify the target definitions revision (commit, or content hash if there is no checkout), and roll out only to the two authorized intended hosts. Confirm that each host has the target revision *after* the definitions change; the snapshot's prior revision observation alone does not establish that. If stale, wait for or use the existing authorized sync path, then reconfirm. On each host independently run `qmd status`; only on success run its authorized setup command. Verify with `qmd collection list`, `qmd collection show <name>` for each expected name, and, when contexts changed, `qmd context list`; compare names, roots, patterns and contexts, and check that any entries removed by this rollout are absent. Do not install qmd, invent sync infrastructure, or contact other hosts. A status, setup, or registry failure retains its actual diagnostic; do not claim success based on sync or setup alone.

**Report if excluded:** “Excluded from the global qmd index: <owner's reason>.” No host report.

**Per-host report:** “<host>: Applied — <target revision>; live registry matches,” only after all required checks succeed. Otherwise use the observed outcome: “Failed — stale canon”; “Failed — <operation>: <diagnostic>”; “Failed — registration mismatch: expected <...>, observed <...>”; “Unchecked — qmd absent”; or “Unchecked — <reason>” (including last-seen-stale where applicable). Preserve an observed setup failure even if later verification is unavailable. Report full success only if both hosts are Applied; registration does not prove embedding freshness.
