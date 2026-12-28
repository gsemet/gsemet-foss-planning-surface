## Summary

The published requirements site showed no test under "Tested by" or "Accepted by" for any path of the eight diagram use cases, and many diagram scenarios had no test at all. This adds a walk for every path, on the preview with its real host logic and again in real VS Code, and gives every diagram scenario a test.

Those walks found two bugs, fixed here. First, with animations on (the default), PlantUML, Excalidraw and draw.io diagrams stayed light after the toolbar's theme button turned the page dark. Mermaid edge labels and the series colours of charts also kept those of the theme before. Second, with your own PlantUML JAR on a Linux machine whose display Java cannot open, each diagram showed an error instead of its picture.

## Deliverables

| Diagrams | Walks | Also run in real VS Code |
| --- | --- | --- |
| Mermaid, PlantUML (built-in and your own JAR), PlantUML files | 6 paths | yes |
| Charts and inline SVG | 2 paths | yes |
| Excalidraw, draw.io, diagrams from a file | 10 paths | yes, a missing drawing engine on the installed package |

The theme fix: each diagram kind watched the theme on its own and looked before the colours had changed. They now share one watcher that waits for the end of the fade.

```mermaid
sequenceDiagram
  participant W as Writer
  participant P as Page
  participant D as Diagrams
  W->>P: theme button
  P->>P: mark the switch, start the fade
  Note over D: before: redraw decision taken here, colours still old
  P->>P: fade ends, mark removed
  D->>P: now: read the colours and draw again
```

```ts
watchPreviewTheme(MutationObserver, document, () => {
  // called once the colours are those of the new theme
  ...
});
```

## Changes

- Fix: `watchPreviewTheme` in `src/page/modules/motion.ts`, used by the Mermaid, PlantUML, Excalidraw, draw.io and chart pages; a drawing pass during the fade no longer hides the change. With unit tests.
- Fix: the product starts Java headless (`-Djava.awt.headless=true`) for your own PlantUML JAR, with unit tests.
- New walks: `test/walks/diagrams.test.ts`, `test/integration/acceptance/diagrams.acceptance.ts` and `diagrams.vsix.acceptance.ts`; the live chart scenario completed into an acceptance walk. The walk bench gains changed files and settings, real programs and a missing engine.
- CI: `diagrams` joins the acceptance matrix; `just dev-ci plantuml` installs PlantUML for that shard only; the acceptance job's limits are set from a measured run.
- Packaging: `.vscodeignore` keeps the package archives that CI caches in the checkout out of the VSIX.
- Requirements: the diagram scenarios with no test now have one, markers that named the wrong scenario corrected.

## Impacts

Diagrams and charts now follow the theme button, and your own PlantUML JAR draws without a usable display. Everything else is tests, CI and documentation.

No screenshot: the change is a redraw after a click, proven by the walks that failed before it (PlantUML, Excalidraw and draw.io stayed light on a dark page).

## Blast radius

Grade: 2. One shared theme watcher for five diagram pages, one CI acceptance shard and more tests; a plain revert restores the previous behaviour.

## Human decisions

- The theme bug is fixed in this pull request, although it was planned to change tests only.
- A small product bug found by these walks is fixed where it is found, with a test.
- A requirement that contradicts reasonable product behaviour is corrected, and the behaviour kept.

## Known gaps

- With the `plantuml` command instead of a JAR, whether Java starts headless is up to that launcher.
- **UNVERIFIED:** the walk with your own PlantUML JAR in real VS Code has not passed yet; it runs only in CI. The same walk on the preview passed there before the Java fix.
- **UNVERIFIED:** the full run in CI (acceptance, integration) and the published site have not been checked yet.
- The new `diagrams` acceptance shard runs on pushes to `main` or on demand, not on pull requests.

## Test plan

- [x] New or changed tests: the new unit tests fail without the fix; each walk fails when its path is broken
- [x] Requirements: markers in code and tests, `just requirements-update`
- [x] Changelog: `fix:` lines under `## Unreleased`
- [x] Local gates: `just check` passed at 0bf3978; the diagram acceptance walks passed before the last rebase, the own-JAR walk against a stand-in
- [x] Review: passed at 0bf3978
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
