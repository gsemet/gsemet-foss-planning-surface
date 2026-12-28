# CR-717 investigation

Smallest change: deps, lock and 3 Mermaid plugins; adapt `mermaidPreview.ts`, `mermaidTheme.ts`, `diagramElements.ts`,
`check-use-case-diagrams.mjs`; move tests, requirements, docs, CHANGELOG. test-electron: version only. flowchartSource: comment only.
Questions for the user: open: none (02-answers.md answers them).
Risks (details below):
- R1 ELK must be set per diagram section, not at the top level
- R2 Colours are CSS variables: `capture.py` misreads them, so visual jobs would give wrong results
- R3 Treemap repaint must write attributes, not `style`
- R4 `layOut` strips the root style that now holds the font
- R5 `check-use-case-diagrams.mjs` still imports DOMPurify, no longer a Mermaid dependency
- R6 Arrow limit 500 to 5,000: values derived from 500
- R7 Lock change: audit exceptions, gitleaks allowance, CR-704 overlap

## Files and entry points

- `package.json`, lock: `mermaid ^13`, `@mermaid-js/{layout-elk,plugin-hand-drawn,plugin-math} ^13`, `@vscode/test-electron ^4`.
- `src/page/modules/mermaidPreview.ts`: before the first `initialize`/`render`, `registerLayoutLoaders` (elk) and
  `registerPlugins` (hand drawn, math) with dynamic imports; `layout: "elk"` per section (R1); a static list of
  `useMaxWidth` types (with `quadrantChart`, `xyChart` spelled as section keys) replacing `mermaidAPI`; drop `themeCSS`
  and the measure element. `COMPACT_SPACINGS` values stay (v13 section defaults are those of 12.4; still <= 60%).
- `src/page/modules/mermaidTheme.ts`: drop `mermaidThemeCss`; move its effects to the repaint (R3). Sankey selectors
  still match v13 (`rect` fill, `stop-color`, `g.link` style).
- `src/core/preview/styles/contentBlockStyles.ts` (l. 304-325) and `src/core/render/mermaidFont.ts`: remove
  `MERMAID_MEASURE_CLASS` and its comments.
- `src/page/modules/diagramElements.ts` `readElements`: `g.node[data-id]`, `g.cluster[data-id]`, `g.edge[data-id]` line =
  path without `.marker` (skip `.edge-thickness-invisible`), `g.edgeLabel[data-id]`. Plus R4.
- `src/core/comments/flowchartSource.ts`: names unchanged on v13 for the test SAMPLES and fixture flowcharts (probe);
  only the `MAX_LINKS` comment (l. 84) is now false.
- `scripts/check-use-case-diagrams.mjs`: file line = `error.line` (counts from the top of the source, comments, directives
  and front matter included), so `MERMAID_DIRECTIVE`, `MERMAID_COMMENT`, `bodyLineOf` and the stand-in go.
- `.dependency-cruiser.cjs:54` (`DOM_ONLY_PACKAGES` must match `@mermaid-js/*`), comments in `scripts/page-bundle.mjs`
  and `scripts/embed-page-assets.mjs` (embed builds with `splitting: false`: the plugins are inlined there).
- Tests that read v12 markup: the spec 3.7 list, plus `test/visual/capture.py` l. 159-205 (R2), not in that list.

## Risks

Probes: real v13 in Playwright Chromium, outside the Studio page (`../scratch/inv/probe/`).

- **R1.** `flowchart`, `state`, `class`, `er`, `requirement` defaulted to ELK in 12.4. A top-level `layout: "elk"` also
  changes mindmap, architecture and swimlane (mindmap drawn 206x210 instead of 414x94). Set it in those five sections.
  The state section has a plugin default `layout: "layered"`; a site value in that section wins over it. The diagram's
  own `layout` still wins (probe).
- **R2.** Fills are `var(--_x)` declared on the root `style`; the computed text fill is `color(srgb 0.8 0.8 0.8)`.
  `capture.py`'s `luminance` divides those 0..1 channels by 255, and it imports the SVG into the page without giving the
  root style back: contrast results would be wrong both ways. `test/shared/mermaidEdgeLabelContrast.ts` already does
  both; reuse its approach. Any other hex-reading assertion needs the same.
- **R3.** v13 treemap: `rect.treemapSection` has `fill-opacity="0.6"`, `rect.treemapLeaf` `"0.3"`; labels have a `fill`
  attribute and no `style`, so `recolourTreemapLabels` now does nothing. Set 0.25/0.2 only over those defaults (an
  author's `fill-opacity` arrives as the same attribute). Label defaults: `var(--_tmiN)` on leaves, the
  `cScaleLabel<N>` literal Studio passes on sections; an author's colour is another literal: keep it.
- **R4.** The root `style` holds `--_ff` and `--_fs`, read by the `font-family`/`font-size` attributes. Stripping it
  measures text in the default font. Set the values on the imported copy through attributes or the CSSOM.
- **R5.** `loadMermaid` does `await import("dompurify")` inside the "Mermaid is not installed" `try`. After the upgrade
  only mermaid-to-excalidraw's nested Mermaid needs it; if npm nests it there, `just requirements-lint` exits 2. v13
  parses in plain Node without the stand-in (probe): delete it.
- **R6.** Found by searching 500: `flowchartSource.ts:84-85,414` (`MAX_LINKS`), REVIEW-088 l. 98. The spec table records
  500 to 5,000 and asks for no cap: keep Mermaid's default. A flowchart of 501 to 5,000 arrows is then drawn (today an
  error) but offers no element comment, which REVIEW-088 still states. Keep `MAX_LINKS`, fix the comment, and do not
  claim "lists what Mermaid draws" above 500. Draw time near 5,000 was not measured. If today's refusal is preferred,
  the alternative is `maxEdges: 500` in `initialize`.
- **R7.** `scripts/audit-exceptions.json` (lodash-es, katex, "only through mermaid-to-excalidraw") and the
  `mermaid-*.js` allowance in `.gitleaks.toml` may go stale: `just security-scan` decides. CR-704 may touch the same
  diagram tests. Outside VS Code (engines `^1.95.0`, Chromium 128), the relative colour syntax needs a recent browser
  for embed and HTML export; not tested.

Checked, no action: the 153 tracked Mermaid sources give the same 9 failures on 12 and 13 (deliberate ones and probe
extraction artefacts); ELK, hand drawn and math draw with no CSP violation and no request under a policy without
`unsafe-eval`; `useMaxWidth: false` still gives numeric sizes equal to the viewBox; SVGs are smaller, so
`mermaidCache`'s 8,000,000 characters is safe. `test/build/bundleSplit.test.ts` limits (entry < 200 KiB, > 10 chunks,
total > 1 MiB) were not measured on the new bundle.

## Questions for the user

None.

## Evidence plan

Kind: dependency upgrade with a visible change (layout sizes, labels, boxes).

- Before/after (C10): the visual harness (`test/visual/capture.py`, `just ci-visual`) on the Mermaid fixtures (06, 40,
  45, 54, 70, 87, 104-106), base head against CR head, in light, dark, cream and high contrast; list the differences and
  attach as in "Screenshots in the PR" of `pull-request.guidelines.md`. Fix R2 first, or the run is not trustworthy. No
  username or home folder in an image. The owner accepts the pictures before merge (02-answers.md).
- Behaviour (C2-C9): Chromium tests in `test/page/` and `checkUseCaseDiagrams.test.ts`; C6 again on the embed package
  (`just ci-embed`).
- Package (C1, C11, C12, C14): `just check`, `just security-scan`, VSIX and embed sizes before and after, the CI unit time.
- test-electron 4 and real window (C13): nothing to see; `gh workflow run ci.yml --ref <branch> -f heavy=true` green.
- Cannot be shown here: HTML export and embed in browsers other than Chromium.
