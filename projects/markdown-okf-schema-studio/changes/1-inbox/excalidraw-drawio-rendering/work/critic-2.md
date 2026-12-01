# Spec critic, round 2 (2026-12-01)

Round 1: 10 of 11 resolved; 2, 5, 6 leave gaps at the sister interface (below). Q1-Q11 carried out.

1. Script marker misses the new markup: webview.ts:315 and :322 test `includes('class="myst-mermaid-figure"')`; step 4 writes `class="myst-diagram-figure myst-mermaid-figure align-center"`, so `{mermaid} a.mmd` alone gets no script (diagram-align AC11); same for PlantUML. Fix: `markers?: readonly string[]` (any matches), default `data-diagram-kind="<id>"`; Mermaid declares both. State that fences of kinds whose fences exist keep today's markup. AC14 (b): multi-class figure and legacy fence both load the script.
2. Per-kind markup not expressible: normalizeDiagram (mystNormalize.ts:52-95) writes class stem `myst-vega-*` for both chart kinds with `data-myst-chart-kind/-files/-errors`, `data-plantuml-file`/`-base` (:210-217), summary "Chart source". Step 4 builds classes from `id` (`myst-vega-lite-diagram`, never selected by vegaPreview.ts) and has no slot for kind attributes. Fix: descriptor `cssName` (default id), `sourceSummary` (default "Diagram source"); a pure per-kind hook or `node.data.diagramAttributes` merged onto the diagram div under prefixes the sanitizer allows or the kind's own rules; AC14 (c).
3. `{mermaid}` is already a mystmd directive (myst-parser dist/myst.js:30 defaultDirectives; myst-directives/dist/mermaid.js: required body, no argument, options label/name/class), so `{mermaid} a.mmd` becomes a mystDirectiveError, never the unknown mystDirective splitDiagramDirective expects (dist/directives.js:46-60). Chief of Staff's decision: remove the names of registered diagram kinds that mystmd already defines (today `mermaid`) from the parse options at every mystParse site, through one shared constant exported by this CR (the D8 rule stays: nothing is registered with the parser); diagram-align applies it to `mermaid`. Say so in D8 and the interface table.
4. The figure container is built too late: the plug-in `render` runs in "normalize nodes" (mystNormalize.ts:265-271, mystRenderer.ts ~537), after "figure captions" (482), "caption-less references" (484), "bare block images" (526). Fix: name a new AST pass "diagram figures" after "includes" (452) and before "figure captions", converting directive and image-link forms; the plug-in render keeps only its sanitizer and style role. Specify the markup of a diagram inside `{figure}`/`{image}` (one figure or nested); with nesting `closest("figure.myst-diagram-figure")` picks the inner one with no align class, so `:align: right` on `{figure}` would not float. AC2 covers it.
5. diagram-align decision 4 says `:name:` wins; this spec follows mystmd (`:label:` wins with a warning, inlineAttributes.js:43-59). Chief of Staff: diagram-align is being revised to follow this spec. Line 340 ("A1 to A10 all hold as written") must be reworded.
6. (a) "Bundle never registers" has no trigger (today `unavailable` only from the kind's bundle, plantumlDiagram.ts:221); export waits 10 s. Name it, e.g. the `error` event of `script[<attribute>]` or the script absent after load; AC8 deterministic.
   (b) Refusal markup changes PlantUML's classes: today `div.myst-plantuml-file-error > p.myst-plantuml-error` (plantUmlFile.test.ts:57, styles test). Write both: `myst-diagram-file-error myst-<kind>-file-error`, as the figure does.
   (c) Floating figures: `figure:is(.align-left,.align-right) > img[data-okf-width] { width: 100% }` does not reach `figure > a > div > img`. Add the rule to diagramStyles.ts; AC3 checks the image fills the floating figure.

## Added by the Chief of Staff (from include-fix's critic, 2026-12-01)

7. 1-inbox/plantuml-include-from-file lands on main before this CR. It adds `plantUmlBases` (the list of data-plantuml-base values a render wrote) on SourceRenderOutput and RenderStage, collected at mystRenderer.ts:209 and :292, and the host adds them to issuedIds. When this CR moves the {uml} read into resolveDiagramFiles and data.diagramFilePath, plantUmlBases must stay filled from the new place; include-fix's test 1 guards it. Name this in the process notes and the interface table.

## Chief of Staff, after round 3 (2026-12-01)

Finding 3 as applied is confirmed: myst-parser 1.7.5 puts its own directives first and the first name wins, so `loadEngine` replaces the exported `defaultOptions.directives` with the list minus `MYSTMD_DIAGRAM_DIRECTIVES`, once at load, with a drift test.

## Round 3 (2026-12-01)

All round-2 findings resolved; finding 3 verified in myst-parser 1.7.5. Two new findings, applied by the Chief of Staff in the spec: (1) bodies parsed by "version admonitions" and raw `<details>` get the conversion (step 4, AC1); (2) kinds sharing a bundle get one script tag (step 5, AC14 e). Spec final.
