# `npm run test:integration` and `npm run test:acceptance` fail on the Windows development machine, on main too

Found by CR-537's Driver (dependency update), 2026-12-02, at `origin/main` f9a111d9, VS Code 1.149.0, Windows 11. Rule 13 of `.agents/guidelines/ci.guidelines.md` asks both runs locally for a change to the extension host, the webview or the real-window tests, so a change that needs them cannot be proved on this machine today (the heavy CI in `workflow_dispatch heavy=true` is green and stood as the proof).

- Integration, part 1: `STEP failed: scroll-sync-suite: the fixture must support inline edits`, preceded by `Failed to fetch dynamically imported module ... textMateTokenizationWorker.workerMain.js` in the VS Code log.
- Acceptance: `trust-004-s1-local-image` and `trust-001-s1-restricted-edit` time out after 30 s; `trust-security.vsix` passes.

To investigate: whether the textMate worker import failure is the cause of the fixture's inline edits failing (an environment or VS Code 1.149.0 issue), and whether the two trust timeouts are the launch-deadline flake already filed (`trusted-suite-launch-deadline-flake`).
