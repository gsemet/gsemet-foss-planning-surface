## Summary

On the requirements site, most ways through the preview use cases showed no test that proves them. This change adds, for each of the 28 paths of the 18 preview use cases, a test that walks it from start to end in a simulated host and one in real VS Code, and gives a test to preview scenarios that no test marked. Walking the paths found two product bugs, fixed here.

## Deliverables

Each path now has a "Tested by" and an "Accepted by" test:

```mermaid
flowchart LR
  P[28 preview paths] --> B[walk bench: real host logic in memory, built page in Chromium]
  P --> W[simulated VS Code window: paths that need a text editor]
  P --> A[acceptance in real VS Code]
  B --> T[Tested by]
  W --> T
  A --> Ac[Accepted by]
```

- One path keeps its earlier narrow-pane walk, and one keeps its earlier acceptance.
- **Back** now returns to the line you left after following a link from the preview. In VS Code, the page scrolled to the top first.
- Closing the preview while the **Export to HTML** save dialog is open no longer reports a false export error.
- Two requirements no longer promise a list of diagnostics after a failed render: the page stays, marked stale, with the reason.

## Changes

- Walks: `test/walks/preview.test.ts`; the walk bench gains changing settings, closing and reopening a preview, and a save dialog answer; the simulated window gains an undo.
- Acceptances: three new groups (`layout-width`, `theme-zoom`, `toolbar-navigation`), new paths in `rendering-core`, and existing real-window tests completed into walks.
- Requirement markers on the preview scenarios, four new Chromium page tests in `test:breakout`, and text corrections of one use case and one scenario requirement.
- CI: the three groups join the `acceptance` matrix. The job and test step limits are at their ceilings (30 and 20 minutes) until a heavy run has measured them.
- Product: `src/page/modules/linkNavigation.ts` and `src/session/features/hostRequests.ts`.

## Impacts

No visual change: the two fixes change where the page stays and which error shows, not what is drawn. In VS Code, an external link clicked in the preview is now opened by the extension only; this was read in the webview's preload script, not observed in a window.

## Blast radius

Grade: 2. The link fix stops a click on a preview link at the document, so link following is the part to check; a plain revert of its commit restores the previous behaviour. The rest is tests, requirements and CI.

## Autonomous decisions

- The two product bugs are fixed here with a small change and a test each, under the owner's standing rule for these walks.
- Four new Chromium page tests run in `test:breakout`; the walks themselves run by `test:walks`.

## Known gaps

- One preview scenario on the `{bibliography}` directive says it reads "Bibliography resolves at build time." with no warning; the product shows the generic placeholder with a warning. Left as it is, for the owner to decide.
- One scenario on the sticky heading band says its width is not reduced in a narrow pane with the contents rail; it is 16 px narrower. Left without a test, for the owner to decide.
- The time limits of the acceptance job are not measured yet.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates
- [ ] Review
- [ ] CI green

## Internal references

CR-708 walks-preview.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
