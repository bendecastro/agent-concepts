# Batch runs

## Open report first

- **Headless batch (`--report` given or no owner present):** do not ask. Carry the latest report's open proposals, if undecided, and any still-open carried items into the new report, each under `## Still undecided from <date>` with its original report path and proposals copied verbatim. They do not count toward the new sample or recurrence counts.

## Batch sampling

The population is parent session JSONL files in scope across all projects (or the named project); child runs belong to their parent. For `since D`, include files modified on or after D; for `last M`, take the M most recently modified files, breaking ties by path. List project folders under `~/.pi/agent/sessions/` to find them.

Sampling is by time across all projects, never ranked or capped per project, so a week spent on one project still yields a full sample. If the population is at most 20, read all of it. Otherwise rank the population by active time. If the machine provides a session time-report tool that lists active time per parent session since a date, use it with D as that date (for `last M`, D is the earliest selected file's modification date) and keep only population files. If it does not, compute each population file's active time from its JSONL timestamps with a short Python snippet (gaps over 600 s are idle); never print whole files. Population files missing from the tool's output (a date filter may drop sessions that started before D) get their time from that same fallback; only files with no timestamps count as zero; break ties by path. Read the top 18 plus 2 chosen from the rest of the population with Python's `random.Random` seeded with the report date (`YYYY-MM-DD`) and `sample` over the remaining paths sorted lexically. Record the seed, all sampled paths with their active time, n sampled and population size in the report; phrase each recurrence as "k of n sampled sessions".
Why: the population and sample make recurrence counts weighable; the full all-project report can overflow tool output.

## Output

Batch mode always writes the report file: the same list under a `## Proposals` heading, each proposal a top-level item starting `1. `, `2. `, …, with its evidence, the sample size and the population. Write it to `--report <path>` if given, else into the report directory ([report-history.md](report-history.md)) as `<YYYY-MM-DD>-<scope>.md`. Use a scope slug such as `since-2026-11-12-all` or `last-20-project`, substituting the project name for `project`. `--report` wins over other output locations the caller names; without it, also honour any caller-named location. In a headless run, do not wait for a pick. The last line of your reply states the report path.
Why: a batch covers more evidence than fits a chat reply, and the owner reviews it later.
