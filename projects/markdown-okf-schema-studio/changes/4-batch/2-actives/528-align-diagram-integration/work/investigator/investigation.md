# Investigation: CR-528 diagram-align (read only, at the base CR-527 head d5c211ce)

Worktree `markdown-okf-schema-studio.worktrees/batch-11-CR-528`, branch `chantier/batch-11/cr-528-...`,
base `chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw`. I changed no worktree file
and ran no test. One node probe of the `{mermaid}` takeover failed with `ERR_MODULE_NOT_FOUND`
(`markdown-it/lib/common/utils.js`: the project resolves modules through its bundler or test
runner); I did not retry. Nothing below claims that behaviour was run; the mystmd facts come from
reading `node_modules/myst-directives/dist/mermaid.js`.

## 1. Files, entry points, smallest change

Base facts (paths under `src/`):

- `core/render/diagramKinds.ts`: registry. `SHIPPED_DIAGRAM_KINDS` holds only `excalidraw`;
  `MYSTMD_DIAGRAM_DIRECTIVES = []`; helpers `diagramKindOfFence`, `diagramKindOfDirective`,
  `diagramKindOfImageUrl`, `diagramScripts`, `diagramScriptConflicts`.
- `core/render/diagramFiles.ts`: `readBudgetedDiagramFile`, `resolveDiagramFiles` (lines 115-143),
  and the old `resolvePlantUmlFile` (lines 76-94, sets `data.plantUmlFile` and
  `data.plantUmlBase = read.path`). It is in `diagramFiles.ts`, not in `mystRenderer.ts` as the spec says.
- `core/render/diagramSites.ts` (`diagramFileRequest`, `isLoneImage`), `diagramDirective.ts`
  (`splitDiagramDirective`), `diagramFigures.ts` (`convertDiagrams`, `drawingNodes`, `refusalNode`,
  `fromDirective`, `fromImage`, `convertFigure`, `asSentenceLink`), `diagramRefusal.ts` (shared texts).
- `core/render/mystRenderer.ts`: `expandIncludes` (185-299; `resolveDiagramFiles` at 201, `chartKindOf`
  branch at 205, `plantUmlFileRequest` branch 210-215, `plantUmlBase: sourcePath` 216-219),
  `resolveChartFiles` (140-181), `RenderState.plantUmlBases` (309), `convertDiagramFigures` (336),
  `TREE_PASSES` (344-499: "diagram figures" 419, version admonitions 425, raw details 467,
  "normalize nodes" 485-487).
- `core/render/mystNormalize.ts`: `normalizeDiagram` (53-96), rules "mermaid diagram" (159),
  "vega chart" (172-183), "plantuml diagram" (187-227, collects `plantUmlBases.add(...)` at about 222),
  `plantUmlFileRequest` (99-119), `NodeVisit`/`NodeRule` carry `plantUmlBases` (125-129), `normalizeNode`
  and `walk` (562-628).
- `core/render/mystEngine.ts`: `loadEngine` already calls `takeOverMystDirectives(parser.defaultOptions,
  MYSTMD_DIAGRAM_DIRECTIVES)`, so adding `"mermaid"` to the constant is the whole `{mermaid}` takeover.
- `core/render/chartData.ts` (`chartKindOf` handles code nodes only), `plantUmlRenderer.ts`
  (`collectSources` line 196 selects `.myst-plantuml-diagram`; `injectPlantUmlDiagrams` about 465-498).
- `core/render/mystBlockTransforms.ts`: `expandVersionAdmonitions` and `normalizeRawDetailsAndKbd`
  already take a `convertParsed` hook (the sister's step 4).
- `session/webview.ts`: hand-written checks at about 307-321 (`class="myst-mermaid-figure"`,
  `class="myst-plantuml-figure"`, `class="myst-vega-figure"`), and `injectMermaidRenderer`,
  `injectChartRenderer`, `injectPlantUmlRenderer` (about 105-129), all to delete.
  `session/webviewScripts.ts` `injectDiagramRenderers` is the registry loop that replaces them (already
  called in `webview.ts` for Excalidraw).
- Page modules: `page/modules/mermaidPreview.ts` (selector `.myst-mermaid-diagram`, `showImage` hard-codes
  alt "Mermaid diagram", no sizing call), `mermaidError.ts` (`div.myst-mermaid-error` with a closed
  `details`), `chartError.ts` (`div.myst-vega-error`, `details` open at line 16), `vegaPreview.ts`
  (reads `data-myst-chart-kind`, `-files`, `-errors`; the `svg` has no role or `aria-label`),
  `plantumlDiagram.ts` (`showImage` alt "PlantUML diagram", `showMessage` writes `p.myst-plantuml-error`
  at about line 221), `plantumlPreview.ts`, `diagramRuntime.ts` (`sizeDrawnDiagram`; the runtime acts only
  for `ownPageModule: false`), `figureSizes.ts`, `exportSnapshot.ts`.
- Styles: `core/preview/styles/diagramStyles.ts` (the sister's source panel rule for both shapes, the
  fill rule, `.myst-diagram-error`) and `contentBlockStyles.ts` (the kinds' own rules, 284-470).
- Other lists naming the kinds' classes or directives; they keep working because the kind classes stay:
  `core/mapping/rawCopyKinds.ts:17`, `rawCopyAlignment.ts:51`, `rawCopyScan.ts:83`,
  `core/render/mystBoxLines.ts:19`, `page/modules/codeCopy.ts:100`, `commentCompose.ts:52`,
  `commentPlan.ts:18`. The first, `rawCopyKinds.ts`, and the three page files already list
  `myst-diagram-figure`. The Coder must still check that the directive-name lists at
  `rawCopyAlignment.ts:51`, `rawCopyScan.ts:83` and `mystBoxLines.ts:19` name `vega-lite` and `vega` (I
  did not confirm it).

Smallest change that meets the spec, in order:

1. `diagramKinds.ts`: four descriptors (`mermaid`, `plantuml`, `vega-lite`, `vega`) with
   `ownPageModule: true`, fences, directives, extensions, `fileMessageClass: "myst-plantuml-error"` for
   PlantUML, `cssName: "vega"` and `sourceSummary: "Chart source"` for both chart kinds, the shared Vega
   bundle for both, and `loadWhen: (s) => s.plantUmlRenderer === "builtin"` for PlantUML. Add `"mermaid"`
   to `MYSTMD_DIAGRAM_DIRECTIVES`. `diagramScriptConflicts` checks the two Vega kinds.
2. `diagramFiles.ts` / `mystRenderer.ts` `expandIncludes`: delete `resolvePlantUmlFile` and the
   `plantUmlFileRequest` branch. After `resolveDiagramFiles`, a per-kind step reads `data.diagramFilePath`
   and sets `node.data.diagramAttributes`: PlantUML `data-plantuml-file` and `data-plantuml-base` (a file
   form: `diagramFilePath`; a diagram of an `{include}`d document: `sourcePath`, keep lines 216-219
   behaviour); charts `data-myst-chart-kind`, `-files`, `-errors`, with `resolveChartFiles` run for every
   chart form and the data base path next to `diagramFilePath` for a chart read from a file.
   `chartKindOf` learns the directive and image-link forms through the registry.
3. `diagramFigures.ts` (the pass): collect `plantUmlBases` where it writes `data-plantuml-base` onto the
   diagram `div`; the pass receives the set from `RenderState`, and so do the two later hooks in
   `mystBlockTransforms.ts` (they add nothing). Change the sentence-link warning so the article fits the
   label: the base writes ``An ${kind.label}``, which gives "An Mermaid", "An PlantUML", "An Chart".
4. `mystNormalize.ts`: delete the rules "mermaid diagram", "vega chart", "plantuml diagram",
   `normalizeDiagram`, `plantUmlFileRequest`, `isPlantUmlNode`, `OPTION_ONLY_BODY` (if unused), and the
   `plantUmlBases` argument of `NodeVisit`, `NodeRule`, `normalizeNode` and `walk`; the "normalize nodes"
   pass calls `walk(state.ast, state.diagnostics)`.
5. `webview.ts`: delete the three hand-written checks and injectors; the registry loop already runs.
6. `plantUmlRenderer.ts` `injectPlantUmlDiagrams`: the injected `img` copies `data-okf-width` and
   `data-diagram-alt` (default "PlantUML diagram"); the message `p` gains `myst-diagram-error`.
7. Page modules: `mermaidPreview.ts`, `plantumlDiagram.ts`, `vegaPreview.ts` / `vegaView.ts` call
   `sizeDrawnDiagram(diagram, drawn)` after each draw and redraw and copy `data-diagram-alt` (Mermaid and
   PlantUML `img` alt; Vega `role="img"` and `aria-label`, falling back to the `div`'s `aria-label`).
   `plantumlDiagram.ts` `showMessage` adds `myst-diagram-error`; `mermaidError.ts` and `chartError.ts` add
   `myst-diagram-error` to the box; the chart `details` becomes closed.
8. `core/directives/diagram.ts` and the sanitizer: the `data-plantuml-*` and `data-myst-*` attributes pass
   by prefix at the base (per the spec); add rules only if a test shows one dropped. The plug-in tables
   are rebuilt when the registry changes.
9. Docs and requirements: rows in the DIAG-134 to DIAG-137 table, an SwRS per new behaviour, a dated
   entry in `requirements/tiers/log.md`, the writing skill
   `skills/writing-for-markdown-okf-schema-studio/` (the table names the four file directives and the
   image links; `SKILL.md` at most 160 lines), `docs/user/`.

## 2. Contract A1 to A10: base code against the spec

| Point | Where it lives at the base | Holds or differs |
| --- | --- | --- |
| A1 registry | `diagramKinds.ts`: descriptors with `ownPageModule`, `attributes`, `fileMessageClass`, `markers`, `loadWhen`, `bundle`; only `excalidraw` is shipped | Holds. `diagramScripts` injects by marker `data-diagram-kind="<id>"`; `diagramScriptConflicts` exists for the same-bundle rule. The four descriptors are to be added. Line numbers in the spec are stale: the `webview.ts` checks are at about 307-321 (spec: 315-328), `normalizeDiagram` at 53-96 (spec: 55-95). |
| A2 shared read | `diagramFiles.ts` `resolveDiagramFiles`, run in `expandIncludes` (`mystRenderer.ts:201`); stores `data.diagramFile`, `data.diagramFilePath`, `data.diagramFileHref`, `data.diagramDirective`, `data.diagramFileError`; records the dependencies | Holds, with one difference: `resolvePlantUmlFile` is in `diagramFiles.ts` (76-94), not in `mystRenderer.ts`; it sets `data.plantUmlFile` and `data.plantUmlBase = read.path`. The `{include}` base stays at `mystRenderer.ts:216-219`. `chartKindOf` (code nodes only) and `resolveChartFiles` (140-181) still serve fences only. |
| A3 refusal texts and markup | `diagramRefusal.ts` (the eight texts and the empty-directive text), `describeDiagramFileRefusal(label, ...)`; `refusalNode` in `diagramFigures.ts` writes `div.myst-diagram-file-error.myst-<css>-file-error > p.myst-diagram-file-message` plus `fileMessageClass`; `plantUmlIncludes.ts` already uses the label "PlantUML" | Holds. The old markup (`div.myst-plantuml-file-error > p.myst-plantuml-error`, `mystNormalize.ts:205-215`) goes with the rule. The empty-directive check of the base is `name === "uml"` only, so an empty `{plantuml}` gets the new shared text, as the spec says. |
| A4 markup | `diagramFigures.ts` `drawingNodes`: classes `myst-diagram-figure`, `myst-diagram`, `myst-diagram-source`, `myst-<css>-*`; attributes `data-diagram-kind`, `aria-label`, `data-diagram-alt`, `data-okf-width`, `data-diagram-file`, `data-diagram-options`; merges `node.data.diagramAttributes`; `a.myst-diagram-file` wrapper; `details.myst-diagram-source.myst-<css>-source`; the hooks in `mystBlockTransforms.ts` | Holds. The base markup of a fence is `figure.myst-<kind>-figure > div.myst-<kind>-diagram[aria-label] + details`; the new one keeps those stems and adds the generic classes and `data-diagram-kind`, so an assertion on the exact string `class="myst-mermaid-figure"` stops matching (risk 1). The `aria-label` text ("Mermaid diagram", "PlantUML diagram", "Chart diagram") must be written from the descriptor label; I did not confirm the exact string `drawingNodes` writes, a render test must. |
| A5 image link, `{figure}`, `{image}` | `diagramSites.ts` (`isLoneImage`, `diagramFileRequest`), `fromImage`, `convertFigure`, `asSentenceLink` in `diagramFigures.ts` | Holds for the structure. Differs in one text: the sentence-link warning is ``An ${kind.label} image link is drawn only when it is alone in its paragraph.`` while the spec wants "A Mermaid ..." (and "A PlantUML", "A Chart"). |
| A6 click | `a.myst-diagram-file` wrapper written by `drawingNodes`; the click code is in the page modules (DIAG-127) | Holds for the markup. I did not read the click handler for fences beyond its selectors; the Coder checks that a Mermaid fence keeps its source-editor click in edit mode now that its figure also has `.myst-diagram-figure`. |
| A7 error display | `diagramRuntime.ts` acts only for `ownPageModule: false` kinds; the modules keep their own texts | Holds for the runtime. Differs on the layout, which is this CR's work: `mermaidError.ts` (closed `details`, no `myst-diagram-error`), `chartError.ts:16` (`details` open, no `myst-diagram-error`), `plantumlDiagram.ts` `showMessage` and `injectPlantUmlDiagrams` (class `myst-plantuml-error` only). The generic `.myst-diagram-error` style is in `diagramStyles.ts`. |
| A8 shared requirements | `requirements/`: StRS DIAG-017 and SwRS DIAG-134 to DIAG-137 are created by the sister | Not checked in the files; the Coder reads them first (`requirements.guidelines.md`). |
| A9 size limits | `MAX_INCLUDED_FILE_BYTES` (5 MiB) and the include budget in `readBudgetedDiagramFile`; `MAX_CHART_FILES = 16` and `describeChartFileRefusal` in `chartData.ts`; PlantUML 1 MiB, 8 levels, 64 files in `plantUmlIncludes.ts` | Holds for the file read, the chart limit and PlantUML. Not verified: Mermaid's `maxTextSize` of 50,000 characters (I did not open `chunk-DSNLSHJZ.mjs` nor draw a `.mmd`); it is an engine behaviour shown by AC6. |
| A10 export | `exportSnapshot.ts:14` `DIAGRAM_SELECTOR` includes `.myst-diagram` and the kind classes | Holds. Vega tooltips absent from the export: not read; AC10 shows it. |

Verdict for the round report: A1, A2 (apart from the location), A3, A4, A6 (markup), A7 (runtime), A9
(file side) and A10 hold; A5 differs by the article of the sentence-link warning; A7 differs on the error
layout, which is this CR's work; the spec's line numbers are stale. None of the differences changes an
owner decision, so no stop to the Chief of Staff.

## 3. How include-fix's `plantUmlBases` is collected at the base

- Collection: the "plantuml diagram" rule in `mystNormalize.ts` (about line 222) calls
  `plantUmlBases.add(node.data.plantUmlBase)` where it writes `data-plantuml-base` onto the diagram `div`.
  The base is set earlier, in "includes": `resolvePlantUmlFile` (`diagramFiles.ts:76-94`,
  `plantUmlBase = read.path`) for a `{uml}` file, and `expandIncludes` (`mystRenderer.ts:216-219`,
  `plantUmlBase: sourcePath`) for a diagram of a document pulled in by `{include}`.
- Transport: `RenderState.plantUmlBases` (`mystRenderer.ts:309`) is passed to `walk`, `normalizeNode` and
  `NodeVisit` (`mystNormalize.ts` 125-129, 562-628) by the "normalize nodes" pass (485-487), returned in
  `MystRenderResult` (`mystTypes.ts:29`), then through `renderPipeline.ts` (52, 140, 210, 264, 339) to
  `RenderStage.plantUmlBases`. `session/features/plantUml.ts:63` `rememberRenderBases` hands each base to
  `preview.plantUml.issuedIds.remember(base)`, which makes it an allowed `from` of an include request.
- Consequence for this CR: the "plantuml diagram" rule is deleted, so the collection moves to the "diagram
  figures" conversion, where `data-plantuml-base` is merged from `node.data.diagramAttributes`. The set
  must also reach the conversions of the two later hooks (they add nothing). `walk`, `normalizeNode` and
  `NodeVisit` lose the argument; `git grep -n plantUmlBases -- src/core/render/mystNormalize.ts` must print
  nothing.
- A `.puml` image link has no base at the base (only the directive sets one); the per-kind step after
  `resolveDiagramFiles` must set it from `data.diagramFilePath` for both forms, and that adds the link's
  base to the set.
- Guard tests: `test/core/render/plantUmlFile.test.ts` test 1 (line 133, "a render lists the include
  bases it wrote": the set equals the `data-plantuml-base` values of the HTML, namely `diagrams/flow.puml`,
  `sub/inner.puml`, `sub/part.md`) and the next test "raw HTML of the document adds no include base" (a
  forged `data-plantuml-base` in raw HTML adds nothing, so the collection must stay on the AST and never
  read the HTML); `test/session/diagReq.plantuml.requirements.test.ts` tests at lines 188, 323 and 340.

## 4. Existing tests that name Mermaid, PlantUML or Vega

A search of `test/` for `mermaid|plantuml|vega|{uml}` finds about 120 files. Those that assert markup,
scripts or error layout, and so would be touched or must keep passing:

Render (core):
- `test/core/render/plantUmlFile.test.ts` (51 hits; DIAG-068 S1 to S8; the `:caption:` test now expects a
  caption; S4 and S5 unchanged; the empty `{uml}` text; test 1 and its neighbour),
  `diagReq.jar.requirements.test.ts` (40; `injectPlantUmlDiagrams` markup gains width and alt, the `p` gains
  `myst-diagram-error`), `plantUmlRenderer.test.ts` (40; same), `plantUmlIncludes.test.ts`,
  `plantUmlJarIncludes.test.ts`, `plantUmlCache.test.ts`, `plantUmlEngine.test.ts` (probably unaffected),
  `diagReq.pipeline.requirements.test.ts` (20), `chartRendering.test.ts` (17; matches
  `myst-vega-figure`), `chartData.test.ts` (`chartKindOf` forms), `mystFeatures.test.ts` (17; matches
  `myst-*-figure`), `mystPaletteRendering.test.ts`, `diagramFiles.test.ts` (10; the removed
  `resolvePlantUmlFile` path), `diagramKinds.test.ts` (18; add the four descriptors and the same-bundle
  rule), `diagramKindFakes.ts`, `writingSkill.test.ts` (5; skill table), `renderPipeline.test.ts`,
  `svgRendering.test.ts`, `checkboxRendering.test.ts`.
- `test/core/preview/`: `contentPatch.test.ts` (16), `diagReq.styles.requirements.test.ts` (13),
  `previewStyles.test.ts`, `themeTokens.test.ts` (the `PREVIEW_THEME_CSS` stylesheet test of AC8).
- `test/core/mapping/rawCopy.test.ts` (4), `test/core/palette/paletteActions.test.ts` (6).

Page:
- `test/page/chartCsp.test.ts` (51; matches `myst-vega-figure`; export), `chartPage.ts`; in
  `test/page/modules/`: `mermaidPreviewEntry.test.ts` (27), `mermaidError.test.ts` (11),
  `mermaidCache.test.ts`, `plantumlDiagram.test.ts` (73), `plantumlFileRequests.test.ts`,
  `vegaChart.test.ts` (37), `chartError.test.ts` (13; the open `details` assertion changes),
  `chartActions.test.ts`, `chartTooltip.test.ts`, `vegaBundle.ts`,
  `diagReq.pageDiagrams.requirements.test.ts` (26), `diagReq.diagrams.requirements.test.ts` (9; matches
  `myst-*-figure`), `diagReq.diagramEdit.requirements.test.ts`, `diagramRuntime.test.ts`,
  `exportSnapshot.test.ts`, `contentMorph.test.ts`, `commentThreads.test.ts`, `codeCopy.test.ts`,
  `editActions.test.ts`, `slashMenu.test.ts`; `test/page/plantumlErrorPicture.test.ts` (14),
  `mermaidLabelFit.test.ts` (13), and the sister's `diagramFileClick.test.ts` (extend per kind).

Session:
- `test/session/diagReq.webview.requirements.test.ts` (16; string checks of the three hand-written
  injections and `myst-*-figure`), `diagReq.chart.requirements.test.ts` (11; matches `myst-*-figure`),
  `diagReq.plantuml.requirements.test.ts` (69; include bases; the link-base session test goes here),
  `diagramScripts.test.ts` (extend: one `vegaPreview.js` tag for both Vega kinds),
  `excalidrawScript.test.ts`, `diagReq.settings.requirements.test.ts`, `boxBlockSourceLines.test.ts`,
  `blockRangeGuard.test.ts`.

Visual and integration:
- `test/visual/renderFixtures.ts` (42; lines 374, 380, 387, 432 match `class="myst-*-figure"`),
  `scenarioAssertions.ts` (53), `scenarioDefinitions1.ts` and `2.ts`, `scenarioIds.ts`, `capture_support.py`
  (48), `capture.py`, fixtures `06`, `12`, `40`, `48` to `51`, `63`; `test/integration/realInput/`
  `liveChart.ts`, `previewWindow.ts`, `renderPatching.ts`; `test/integration/exportHtml.test.ts`,
  `projectFeatures.test.ts`; `test/probe/chartShots.ts`.
- `test/security/builtPackage.test.ts`, `package-contract.test.ts`, `trustReq.pageBuild.requirements.test.ts`
  and `test/build/bundleSplit.test.ts` name the bundles; unaffected unless a bundle changes.

New tests the spec requires: render tables per kind and form; the registry test; a stylesheet test; page
tests per module for `sizeDrawnDiagram` and the alt copy; a JAR `injectPlantUmlDiagrams` width and alt
test; the `.puml` link base and the `plantUmlBases` equality; the session include test with the link's
base; the "unavailable" never given to the four kinds; a visual scenario in the `diagrams` group (cream and
dark); export tests.

## 5. Risks

1. Strings that match the old class. `rewritten.html.includes('class="myst-mermaid-figure"')` (and
   plantuml, vega) in `webview.ts` stop matching, because the new `figure` carries
   `class="myst-diagram-figure myst-mermaid-figure"`. They are deleted by this CR, but tests with
   handwritten HTML (`diagReq.webview.requirements.test.ts`, `chartCsp.test.ts`, `diagramScripts.test.ts`)
   and the visual harness `renderFixtures.ts` (374, 380, 387, 432) and `chartShots.ts` must carry
   `data-diagram-kind="<id>"` on the diagram `div`. A page with only a link or a directive needs the
   marker, not a class string. Search: `git grep -n -e myst-mermaid-figure -e myst-plantuml-figure -e myst-vega-figure`
   (22 files across `src` and `test`).
2. Two chart kinds, one stem. Both write `data-myst-chart-kind` and the class stem `vega`, while the script
   marker for `vega` is `data-diagram-kind="vega"`. Code that maps the stem to the chart kind must read
   `data-myst-chart-kind`. Search `data-myst-chart-kind` and `chartKindOf`.
3. Chart data base path. A chart read from a file resolves its relative data URLs next to the file
   (`data.diagramFilePath`); a fence or a body resolves next to the document (DIAG-122). `resolveChartFiles`
   takes the document today; the new argument must not change fence behaviour. Search `resolveChartFiles`
   and `chartDataUrls`; `MAX_CHART_FILES = 16` is shared.
4. PlantUML message `p` and refusal. Tests assert `p.myst-plantuml-error`; the spec allows adding
   `myst-diagram-error`. Selectors like `div > p.myst-plantuml-error` still match. The old refusal
   `div.myst-plantuml-file-error` gets generic classes too. Search `myst-plantuml-file-error` and
   `myst-plantuml-error`.
5. The article of the sentence-link warning. "Mermaid", "PlantUML" and "Chart" take "A"; "Excalidraw" takes
   "An". Do not guess from the first letter alone. Search `image link is drawn only when it is alone`.
6. `{mermaid}` takeover. With `"mermaid"` in `MYSTMD_DIAGRAM_DIRECTIVES`, mystmd's own `mermaid` node no
   longer appears; the `node.type === "mermaid"` branch of the old rule goes with it. The directive-name
   lists at `rawCopyAlignment.ts:51`, `rawCopyScan.ts:83` and `mystBoxLines.ts:19`, and comment or edit
   paths that look for `.myst-mermaid-figure`, need a check now that the figure comes from a
   `mystDirective`. I did not run a parse to confirm the node shape; the Coder shows the diagnostics list
   at the three parse sites (main parse, an included file, a nested parse inside an admonition).
7. Bodies parsed after the pass. Once the three normalize rules are gone, a fence inside `{versionadded}`,
   `{deprecated}` or a raw `<details>` draws only through the `convertParsed` hooks. A missing hook is a
   silent regression: the fence shows as plain code. AC12 compares with the base output.
8. `plantUmlBases` loss. If the collection is not moved, or the set is not passed through, the host refuses
   every include from a `{uml}` file (`from` not issued), which no markup test sees; test 1 and the session
   test at line 188 catch it.
9. Sizing target. `figureSizes.ts` `applyFigureSizes` selects `.myst-diagram svg[data-okf-width]`; the JAR
   `img` is found by `contentPatch.ts:119` (`img[data-okf-width]`). If the Vega module sets the attribute
   on `div.myst-vega-view` and not on the inner `svg`, the figure floats with no width.
10. The 800-line ratchet and `just check`. `mystRenderer.ts` (624), `mystNormalize.ts` (609) and
    `webview.ts` (364) shrink; new code goes into new modules. Helpers left unused (`chartData.ts`,
    `mystNormalize.ts`) fail the unused-exports check.
11. Visual stability. Moving the fences onto the generic markup changes the DOM of every Mermaid, PlantUML
    and chart fence; the existing visual scenarios must keep their baselines (the kinds' CSS stays).

## 6. Questions only the user can answer

None. The spec's open points are closed by the owner's answers (diagram-align-Q1 A and Q2 A, diagrams-native
Q6, Q9 A and Q10 A). The differences found (the article of the warning, the function's location, stale
line numbers) are the Coder's to settle and to list in the round report.

## 7. Evidence plan (what a Verifier must show by the real flow)

Kind of change: a visible product change (new directives and image links, shared options, error layout)
plus a code move with no visible effect for fences. The project's rules on evidence
(`pull-request.guidelines.md`, the visual harness) rank above this plan; where they are silent this plan
decides. The base's state is shown from a detached worktree of the base head.

1. Real rendering, the visual scenario of the `diagrams` group, cream and dark, in the project's e2e
   environment: one document with, for each of Mermaid, PlantUML (built-in) and Chart (both kinds): a fence,
   a directive with a body, a directive with a file, an image link, a `{figure}` with `:align: right`,
   `:width: 40%`, `:caption:` and `:label:`, and one broken file. Screenshots: the drawn pictures, the
   numbered caption, the floated figure at 40%, the error box, and the source panel shown, closed, for each
   kind and each shape (the computed `display` through `shownSource` in `scenarioAssertions.ts`, selectors
   like `figure > a.myst-diagram-file ~ details.myst-mermaid-source`). No image shows the user name or the
   home folder (floor point 8): use a neutral project folder.
2. Commands and their output, run at the pushed head by the Verifier:
   - `git grep -n plantUmlBases -- src/core/render/mystNormalize.ts` prints nothing;
   - `git grep -n -e injectMermaidRenderer -e "myst-mermaid-figure" -e "myst-plantuml-figure" -e "myst-vega-figure" -- src/session/webview.ts` prints nothing;
   - the render, page and session tests of the AC list pass, with `plantUmlFile.test.ts` test 1, DIAG-068
     S4 and S5, DIAG-053, DIAG-122 and DIAG-129 unchanged; `git diff <base>..HEAD -- test/` shows no
     assertion removed or weakened apart from the listed exceptions (the DIAG-068 S2 caption, the chart
     `details` open state, exact markup that only gains generic classes or `myst-diagram-error`);
   - `just requirements-lint`; `just requirements-update` leaves no diff;
     `uv run --no-sync --group requirements okfreq validate --check-links --project-root .`; the
     `git diff <base> --` of StRS DIAG-001 and DIAG-006 is empty;
   - `just check`, `just preflight` (static stage on Windows), then the heavy CI on the branch
     (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head (the gate log's first line
     names the full SHA).
3. Diagnostics: the list for `{mermaid} a.mmd` is empty at the three parse sites (the render test's
   output); `:class:` gives the unknown-option warning; `:label:` wins over `:name:` with a warning.
4. Scripts: the page HTML of a page with a link only, a directive only and a fence only holds the right
   script tag; a page with `vega-lite` and `vega` holds one `vegaPreview.js` tag (the extended DIAG-129
   test output).
5. Export: the exported HTML of a page with a file-based Mermaid figure and a file-based chart holds the
   drawings; the chart has tooltips in the preview and none in the export (export test, as
   `test/page/chartCsp.test.ts`).
6. A changed file redraws: edit the `.mmd`, `.puml` and `.vl.json` in the real window and show the picture
   change; a `.puml` that `!include`s a sibling is served from the link's base (the session test, and in the
   real flow the PlantUML include scenario of `test/visual/fixtures/51-plantuml-include.md`).

What cannot be shown: the JAR path needs Java and the PlantUML JAR, which a headless run may lack, so the
width and alt of the JAR `img` are shown by the render test on `injectPlantUmlDiagrams`, not by a
screenshot; the Mermaid 50,000-character picture is shown by a page test (same result as the fence), not
by a screenshot; page tests do not load the stylesheet, so the computed `display` of the source panel is
shown only by the visual scenario. I ran none of these checks.
