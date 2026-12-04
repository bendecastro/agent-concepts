# What a usability lab needs

A lab is the small kit that lets testers drive the real build in a throwaway world and lets the replayer rebuild the same state. Build it once per product, keep it outside the product's source tree or in a folder testers never read, and reuse it across passes.

- **Frozen build.** A copy of the build under test with a file naming its version or commit. Testers and replayers both run this copy, not whatever the checkout holds today.
- **Seeded synthetic fixture.** Generated from fixed random seeds so every start is identical. Realistic size plus edge data (empty, very long, missing fields, unreachable content), and the state real users accumulate: part-read and finished items, media, history and undo entries spread over past days, saved views or collections. Why: a fixture with no reading progress or history cannot show friction in resuming, undo or activity, and the calibration run missed exactly those.
- **Upgrade path.** A way to start from an older release on the same fixture and then switch to the frozen build on the same profile, so the upgrader persona can check that data survives. Build older releases in scratch folders; never touch the main checkout's branches or worktrees.
- **Tester-only commands.** A thin CLI or tool set offering only what a user has: screenshot, keys, typing, pointer at coordinates, scroll, window size, theme, tabs, start and stop. No source, accessibility tree, logs or console. One session per tester, addressed by its own folder, so parallel testers never touch each other's browser.
- **A replayer-only diagnostics command** (current address, viewport, accessibility tree, console errors). Leave it out of the tester guide.
- **Offline media.** Block the network, and serve the fixture's images, posters and article pages from a local server inside the lab. Why: offline placeholders hide real rendering problems and get reported as findings.
- **A tester guide** written for a user: what the product is, the commands, and the lab's limits stated plainly (what it cannot reach, which pages are expected to fail).
- **Cleanup.** Each session lives in its own scratch folder; stop, an idle timeout and termination close the browser and servers and delete the folder.
- **A smoke test** that starts a session, acts, takes screenshots, stops, and then checks the session folder, servers and browser are gone; a second one covers the upgrade path.

Run the lab on the local machine directly, not through build or test offload wrappers. Why: sessions hold a browser and local servers across many short commands, and a wrapper that moves or ends the run breaks them.
