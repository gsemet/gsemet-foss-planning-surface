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
- Requirements: the diagram scenarios with no test now have one, markers that named the wrong scenario corrected. Three rows corrected to the product: `SwRS-MDOKFSTUDIO-DIAG-003` S5 (drawings run one at a time), `DIAG-016` S1 and `DIAG-044` S5 (headless Java).
- Two workflow-test assertions change: the `diagrams` shard sets up with `just dev-ci plantuml`, so they compare the other set-ups with the shards without PlantUML. They also fail now when a walk file is anywhere in `test:breakout`.

## Impacts

Diagrams and charts now follow the theme button, and your own PlantUML JAR draws without a usable display. Everything else is tests, CI and documentation.

No screenshot: the change is a redraw after a click, proven by the walks that failed before it (PlantUML, Excalidraw and draw.io stayed light on a dark page).

## Blast radius

Grade: 2. One shared theme watcher for five diagram pages, one CI acceptance shard and more tests; a plain revert restores the previous behaviour.

## Human decisions

- The theme bug is fixed in this pull request, although it was planned to change tests only.
- A small product bug found by these walks is fixed where it is found, with a test.
- A requirement that contradicts reasonable product behaviour is corrected, and the behaviour kept.

## CI

- Full run at 0bf3978, green: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52195295282 (`acceptance (diagrams)` 138 s, live chart in `integration (2)`, both own-JAR walks with PlantUML 1.2020.02).
- Full run at this head, still running when this was written: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52208611802. The head differs from 0bf3978 by two lines of one workflow test.
- `acceptance` limits: job 12 min and test step 7 min for `diagrams`, set from run 52141737466 (shard 4 min 02, test step 3 min 11); the other shards keep 5 and 3.
- `visual-3`: 275 s on `main` before, 318 s with these walks; every visual job stays under 9 min.
- Walk times in ms: 001 S1 3527, S2 377; 002 S1 1802, S2 1713; 003 S1 3747; 004 S1 521, S2 520; 005 S1 2157, S2 1747; 006 S1 1918, S2 1710, S3 524; 007 S1 969, S2 738, S3 1249; 008 S1 1935, S2 321, S3 514.

<details><summary>How each walk was broken to prove it fails</summary>

| Walk | Break | What failed |
| --- | --- | --- |
| 001 S1 | the Mermaid action selects "End" (`blockEditActions.ts`) | `"Start" is selected`: 'End' !== 'Start' |
| 001 S2 | the parser error opens (`mermaidError.ts`) | "the parser error is folded": '' !== null |
| 002 S2 | the engine failure message reworded (`plantumlDiagram.ts`) | the expected message is not matched |
| 003 S1 (stand-in JAR) | `PLANTUML_MAX_CONCURRENT_RENDERS` 2 to 3 | "3 programs at once" |
| 004 S1 | `includeWatch.remember` removed (`session/features/plantUml.ts`) | timeout: the drawing keeps the old include text |
| 004 S2 | `diagramKinds` `.puml` to `.plantuml` | timeout waiting for 2 PlantUML pictures |
| 005 S1 | the chart theme observer returns at once (`vegaPreview.ts`) | timeout: 4 charts drawn again |
| 005 S2 | SVG figure without source position (`svgPictures.ts`) | the block editor field never shows |
| 006 S3 | the empty-drawing error removed (`excalidrawPreview.ts`) | timeout: the four scenes say why they are not drawn |
| 007 S1 | `dependencies.add` removed (`diagramFiles.ts`) | timeout: 2 Mermaid pictures, "BrowserServer" |
| 007 S2 | `right` removed from `ALIGNMENTS` (`diagramFigures.ts`) | 'none' !== 'right' |
| 007 S3 | the diagram not wrapped in its file link | timeout: the host opens the file |
| 008 S2 | `pickPage` always takes the first page (`drawioPreview.ts`) | 'OverviewStart' != 'FlowBegin' |
| 008 S3 | a missing page returns the first one | timeout: the three diagrams say why they are not drawn |
| 002 S1 | the theme fix removed (`watchPreviewTheme`) | timeout: the diagrams drawn again |
| 006 S1 | the theme fix removed (`watchPreviewTheme`) | timeout: the diagrams drawn again |
| 006 S2 | the theme fix removed (`watchPreviewTheme`) | timeout: the diagrams drawn again |
| 008 S1 | the theme fix removed (`watchPreviewTheme`) | timeout: the diagrams drawn again |

</details>

<details><summary>The 31 scenarios that had no test (none removed)</summary>

| Scenario | Done | Test |
| --- | --- | --- |
| 001 S6 | written; a marker moved from S2/S5 | `mermaidCompact`, `previewStyles` |
| 002 S5 | written (edge label contrast at least 4.5) | `mermaidCompact` |
| 003 S5 | marked and written | `mermaidPreviewEntry`, `plantumlDiagram`, `vegaPreview` (new file) |
| 004 S4 | marked | `mermaidError` K3 |
| 005 S2 | written | `editActions` T26 |
| 006 S2 | written | `diagramKindsShipped` |
| 006 S5 | written | `plantumlDiagram` |
| 007 S1, S2 | written (only boolean true selects the JAR) | `restrictedSettingsSession` |
| 008 S5, S6 | written | `plantumlDiagram` |
| 009 S1 | completed | `plantumlDiagram` |
| 010 S2, S5 | written (the old malformed-request test split in two) | `plantumlFileRequests` |
| 012 S2 | marked (replaces a wrong S3) | `diagReq.plantuml` |
| 012 S5 | written | `dependencyWatch` |
| 013 S1 | marked | `plantUmlIncludes` |
| 013 S3, S4 | written | `plantUmlIncludes` |
| 013 S6 | completed | `plantUmlIncludes` |
| 015 S4, S5 | completed | `plantUmlFile` |
| 016 S4, S5 | marked | `plantUmlRenderer` |
| 016 S6 | marked | `plantUmlRenderer`, `processRunner` |
| 017 S1 | marked | `plantUmlRenderer` |
| 017 S6 | completed | `plantUmlRenderer`, `diagReq.jar` |
| 018 S7 | marked and written | `processRunner` |
| 019 S5 | written and marked | `diagReq.plantuml`, `contentPatch` T34 |
| 028 S3 | marked and written | `bundleSplit`, `diagramKindsShipped` |
| 047 S1 | completed | `plantUmlCache` |

Markers corrected:

- `bundleSplit`: 001 S2 and 046 S1 removed. `scenarioDefinitions2` v17: the same two removed.
- `previewStyles`: 001 S2/S5 to S6. `mermaidPreviewEntry`: 003 S1 removed from the element-ids test.
- `diagReq.plantuml`: 012 S3 to S2, 012 S6 and 017 S2 removed. `plantUmlEngine`: 017 S2 removed, 007 S4 added.
- `plantUmlIncludes`: 012 S8 moved. `plantUmlConfiguration`: 016 S1 to S3, 007 S4/S6 to S1/S2.
- `diagramFileLimits`: 016 S1 to 018 S2. `plantUmlJarIncludes`: 016 S2 removed.
- `plantUmlRenderer`: 016, 017, 018 and 019 scenario numbers put on the tests that show them.
- `processRunner`: 016 S8 to 018 S4/S5; 018 S4, S5 to S3. `diagReq.jar`: 017 S8 and 018 S8 removed.
- `plantUmlCache`: 018 to 047 S1 and 016 S8. `diagramFileJar`: 019 S1 to S2. `contentPatch` T34: 019 S5.
- `diagReq.chart`: 028 S2 removed, added on the shell key tests. `vegaChart`: 022 S2/S3/S1 set right.
- `rendererBridge`: 003 S3 only. `diagReq.pageDiagrams`, `renderPatching`: 003 S1 removed.
- `mermaidCache`: 003 S2 to S1 and S2. `diagReq.svgClick`: 026 S1 added.
- `plantumlDiagram`, `diagramFileErrors`, `diagramFileScenarios`, `scenarioDefinitions2`: 008, 009, 010,
  014 scenario numbers corrected. `settingsRegistry`: 007 S7 removed (now 007 S5 in `scenarioDefinitions2`).
- `drawioPage`: 032 S1, S2 (Excalidraw) removed. `diagramSourcePanelStyles`: 035 S1 removed.

</details>

## Known gaps

- With the `plantuml` command instead of a JAR, whether Java starts headless is up to that launcher.
- **UNVERIFIED:** the published requirements site; the site built in CI shows all 18 paths tested and accepted.
- The new `diagrams` acceptance shard runs on pushes to `main` or on demand, not on pull requests.

## Test plan

- [x] New or changed tests: the new unit tests fail without the fix; each walk fails when its path is broken
- [x] Requirements: markers in code and tests, `just requirements-update`
- [x] Changelog: `fix:` lines under `## Unreleased`
- [x] Local gates: `just check` passed; the diagram acceptance walks passed in the full run at 0bf3978
- [x] Review and verification: passed at ddf2177
- [x] CI green: pull request checks at ddf2177

🤖 Generated with [Claude Code](https://claude.com/claude-code)
