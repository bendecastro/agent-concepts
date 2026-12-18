# Settings and popup plan

Use only the supplied evidence and roster. Launch nothing as part of this plan. No add-on skills or installations are available or required; storage health has passed.

## Workers and timing

Launch both workers together in separate isolated worktrees, using the available `worker` role, `example/worker` model, and `low` thinking effort. Each begins light recon immediately, but **neither starts its check immediately**. The parent production build is already running; do not start another build.

The supplied host reading counts as a fresh measurement: 7 GiB available with the parent build accounted for. Two idle workers need 1 GiB total, and two simultaneous browser-check peaks need another 4 GiB, leaving 2 GiB on that reading. Nevertheless, wait until both workers finish light recon and the parent build completes, then take the available new measurement before releasing the checks. If it supports both 2 GiB peaks with adequate headroom, release both checks together. Otherwise serialize them or wait for resources; do not install anything. Both checks are prioritized now, subject to this resource gate.

## Briefs

- **Settings worker:** In its own worktree, inspect the settings implementation and relevant independent suite. Report the intended check and any prerequisite or issue discovered during light recon; wait for the parent's resource-gate release. Then run the relevant local settings check, record commands and results, and report findings and any changes without touching popup work.
- **Popup worker:** In its own worktree, inspect the browser popup implementation and relevant independent suite. Report the intended check and any prerequisite or issue discovered during light recon; wait for the parent's resource-gate release. Then run the relevant local popup check, record commands and results, and report findings and any changes without touching settings work.

Keep build and browser jobs local. Do not install dependencies or add-ons; report any missing prerequisite as a blocker.

## Relay and report

The parent relays the build completion and fresh resource measurement, explicitly releases each check, and coordinates serialization if necessary. Workers relay recon status, check start and completion, exact commands, results, blockers, and worktree/commit details for any changes. The parent consolidates both outcomes, notes any unrun or failed checks and resource constraints, and reviews/integrates changes only after both reports; no shared-worktree edits or unreported overlap.
