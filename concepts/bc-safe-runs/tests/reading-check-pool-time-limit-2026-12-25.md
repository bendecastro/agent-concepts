# Reading check: a time limit for commands sent to a machine pool (2026-12-25)

Source: work item `348-pool-command-limit-counts-the-wait`. In one run of another project, 14 of 271 short pool commands were killed by the child agent's own limit of 50 to 180 seconds; at least 5 of them were still choosing or waiting for a machine.

The rule is one fixed action at a named moment (sending a command to a shared pool) with a fixed number and nothing to weigh, so the test rule in the root `AGENTS.md` allows a reading check instead of a pressure test.

| Case | By the text |
|---|---|
| A test that takes 12 seconds, sent to a pool | limit of at least 5 minutes: "also when it normally takes seconds" |
| A 20-minute build, sent to a pool | longer than 5 minutes, because 5 is the least and not the limit to use; started in the background with a marker, as § Long waits says |
| The same 12-second test, run on this computer | no rule: it was not sent to a pool |
| A child that got only the packet line | limit of at least 5 minutes: the packet line holds the rule and its reason |

§ Long waits does not contradict it. That section decides by how long a command takes whether it runs in the background; this rule sets the earliest moment it may be killed. A 12-second pool command still runs in the foreground, with a limit of 5 minutes.

Result: pass on reading, in both places. No model was run. A command that really hangs in a pool is noticed later than before; the rule accepts that.
