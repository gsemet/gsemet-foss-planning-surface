# Charts and diagrams take the theme's colours (`chart-theme`)

Read [01-intent.md](01-intent.md) first. Every development rule is in the project constitution
(`.agents/constitution.md`) and the guidelines it links to; this spec does not restate them.

## Base

`origin/main` at `0e7bcf5f` (fetched 2026-12-01). Versions: Vega 6.4.0, Vega-Lite 6.5.0, Mermaid
12.2.0. Line numbers below are at that commit.

## What the code does today

- `src/page/modules/vegaChart.ts`:
  - `chartConfig` (line 109) sets `range: { category: categories, ordinal: { scheme: "blues" } }`.
    No `heatmap` or `ramp` is set, so Vega uses its default blue/viridis ramps.
  - `vegaMarkColours` (lines 35-44), used by full Vega only, paints `line`, `area`, `rect`,
    `symbol`, `arc` and `trail` with the accent. `path`, `shape` and `rule` keep the Vega default.
- `src/page/modules/chartTheme.ts`: `chartThemeFrom(read, backgroundColor, fontSize)` builds a
  `ChartTheme` from the page tokens. Dark means a background luminance below 0.18 (transparent
  counts as light). The palettes `LIGHT_CATEGORIES` and `DARK_CATEGORIES` (8 colours each) live in
  `vegaChart.ts`.
- `src/page/modules/mermaidPreview.ts`:
  - The theme variables (lines 72-82) are `primaryColor` (code-block background), text and line
    colours, border, secondary and tertiary colours, font. No `cScale*` and no `darkMode` are set.
  - Mermaid's `base` theme then derives `cScale0`-`11` from `primaryColor`, darkened by 25%. For a
    dark code-block grey this gives near-black, so the treemap is black in dark themes.
  - `cScale` also colours the mindmap, timeline and kanban sections.
  - The SVG is shown as a `data:` image (line 135), so page CSS does not reach inside it. Only the
    diagram's own `<style>` (Mermaid `themeCSS`) and the SVG text itself can change it.
- Mermaid Sankey (Mermaid code, read-only):
  - node rects are filled from `d3.scaleOrdinal(schemeTableau10)`;
  - links are gradients (`linkColor: "gradient"`, `linearGradient` stops in `stop-color`);
  - each `g.link` gets an inline `style="mix-blend-mode: multiply"`, and the diagram CSS also has
    `.link { mix-blend-mode: multiply; stroke-opacity: .5 }`;
  - the root carries `aria-roledescription="sankey"`.
- Mermaid treemap (Mermaid code): sections are `rect.treemapSection` (fill `cScale`, inline
  `fill-opacity` 0.6, stroke `cScalePeer`); leaves are `rect.treemapLeaf` (fill-opacity 0.3). Every
  label (`treemapLabel`, `treemapValue`, `treemapSectionLabel`, `treemapSectionValue`) gets an
  inline `fill:` taken from `cScaleLabel`.
- `src/page/modules/mermaidCache.ts`: `diagramKey(themeVariables, source)` is
  `JSON.stringify([themeVariables, source])`. A theme change redraws only because `themeVariables`
  changes.

## Change 1: one chart palette shared by Vega and Mermaid

In `src/page/modules/chartTheme.ts`:

- Move `LIGHT_CATEGORIES`, `DARK_CATEGORIES` and the `ChartTheme` interface here from
  `vegaChart.ts`. `vegaChart.ts` imports them, so the dependency goes one way only
  (`vegaChart` → `chartTheme`). The Mermaid bundle can then import `chartTheme.ts` without pulling
  the Vega config into its bundle.
- Add `chartCategories(theme): string[]`, the code now inlined in `chartConfig`:
  `[theme.accent, ...palette.slice(1)]`, with the palette chosen by `theme.dark`.
- Add `background: string` to `ChartTheme`, filled by `chartThemeFrom` from the background it
  already receives.
- Add `rampLow(theme): string`: the background mixed with the accent at 10%
  (`RAMP_LOW_ACCENT_SHARE = 0.1`, a named constant).
  - A small parser reads `#rgb`, `#rrggbb`, `#rrggbbaa`, `rgb()` and `rgba()`.
  - When the background or the accent does not parse, or the background is transparent, it falls
    back to the prototype's constants: `#eef3fa` (light) and `#262c35` (dark).
  - It returns `#rrggbb`.

No other caller changes: `vegaPreview.ts` still calls `chartThemeFrom`, and its cache key already
holds the whole theme, so the new `background` field enters the key for free.

## Change 2: Vega ramps and muted links (`vegaChart.ts`)

- `chartConfig`: `range: { category, ordinal: { scheme: "blues" }, heatmap: [low, accent],
  ramp: [low, accent] }`, with `low = rampLow(theme)`. Both Vega-Lite and full Vega get it, since
  both configs spread `chartConfig`. `ordinal` is left as it is (out of scope).
- `vegaMarkColours` (full Vega only, as the other mark colours): add `path: { stroke: muted }`,
  `shape: { stroke: muted }`, `rule: { stroke: muted }`. Vega-Lite already colours rules from its
  own config and is not changed.
- A colour or scheme written in the spec still wins: these are `config` defaults, as today.

## Change 3: Mermaid colours from the chart palette (`mermaidPreview.ts`)

- Build `const theme = chartThemeFrom(themeVariable, bodyBackground, fontSize)`.
  - `themeVariable` is the existing reader that drops CSS system colour keywords.
  - `bodyBackground` is the body's computed `backgroundColor`, as in `vegaPreview.ts`.
- Add to the theme variables, for `i` in 0..11:
  - `cScale<i>` and `cScalePeer<i>` = `chartCategories(theme)[i % 8]`;
  - `cScaleLabel<i>` = `#ffffff` in light, and `--studio-editor-background` (fallback `#1e1e1e`)
    in dark.
  - Mermaid's `base` theme re-applies given variables after it derives its own, so these values
    stay as given.
- Do not pass `darkMode`: it would change how Mermaid derives every other colour, which is out of
  scope.
- `cScaleLabel` is for the diagrams that draw solid section fills with labels on them (mindmap,
  timeline, kanban). White on the light palette and the background on the dark palette keep their
  labels readable.
- Visible side effect, accepted: mindmap, timeline and kanban sections take the chart palette
  instead of the near-black derived greys. The CHANGELOG line says so.
- `--studio-textLink-foreground` (the accent) is now read by Mermaid. Add `textLink-foreground` to
  `MERMAID_THEME_TOKENS` in `test/core/preview/themeTokens.test.ts` (DIAG-005 S1/S2 check that
  each token is in the token map).

### Treemap: readable labels (departs from the prototype)

The prototype uses `cScaleLabel` (white or background) for the treemap labels too. Those labels sit
on 30% and 60% tints, where white or background text measures about 1.5:1. A constant `themeCSS`
(new module `src/page/modules/mermaidTheme.ts`, function `mermaidThemeCss(theme)`) fixes this:

```css
.treemapLabel, .treemapValue, .treemapSectionLabel, .treemapSectionValue { fill: <foreground> !important; }
rect.treemapSection { fill-opacity: 0.25 !important; }
rect.treemapLeaf { fill-opacity: 0.2 !important; }
.links > .link { mix-blend-mode: normal !important; }
```

- `!important` is needed because Mermaid writes the label `fill` inline.
- Foreground text contrast, computed over the 8 palette colours (minimum), with
  `#ffffff`/`#1f1f1f` light and `#1e1e1e`/`#e6e6e6` dark:

  | Opacities (section / leaf) | Light, section | Light, leaf | Dark, section | Dark, leaf |
  | --- | --- | --- | --- | --- |
  | Mermaid's 0.6 / 0.3 | 6.46 | 5.21 | 3.14 | 2.42 |
  | This spec's 0.25 / 0.2 | 11.49 | 9.07 | 7.46 | 5.07 |

  The lighter tints are what keep the dark-theme leaves at 4.5:1 or more.
- An author `classDef` or `style` still applies to the fill and stroke. Only the label colour and
  the two opacities are forced.
- `themeCSS` is passed to `mermaid.initialize` next to `themeVariables`. Mermaid compiles it into
  the SVG's own `<style>`: no page style is added, and the CSP is unchanged.

## Change 4: Sankey links and nodes

- **Links:** the `.links > .link { mix-blend-mode: normal !important }` rule above beats both the
  inline style and Mermaid's CSS. `stroke-opacity` stays at Mermaid's 0.5. `linkColor` stays at its
  `"gradient"` default; it is not set explicitly.
- **Nodes:** add `recolourSankey(svg: string, categories: readonly string[]): string` to
  `mermaidTheme.ts`.
  - It runs only when the SVG root carries `aria-roledescription="sankey"` (a string test before
    any parse). Any other diagram is returned unchanged.
  - It parses with `new DOMParser().parseFromString(svg, "image/svg+xml")`. On a `parsererror` it
    returns the input unchanged.
  - It maps each Tableau10 colour (`#4e79a7`, `#f28e2c`, `#e15759`, `#76b7b2`, `#59a14f`,
    `#edc949`, `#af7aa1`, `#ff9da7`, `#9c755f`, `#bab0ab`, a named constant in the order of d3's
    `schemeTableau10`) at index `i` to `categories[i % categories.length]`.
  - It applies the map to node `rect` `fill`, gradient `stop` `stop-color` and link `path`
    `stroke`. The comparison ignores case. A colour that is not in Tableau10 (an author's
    `nodeColors`) is left as it is.
  - It serializes with `XMLSerializer`.
  - Mapping by Tableau10 index (rather than by order of appearance, as the prototype does) gives
    the same node the same colour on every draw, and keeps author colours.
- **Labels** already take `primaryTextColor` (the foreground) through the root `fill`; nothing to
  do.
- **Where:** in `mermaidPreview.ts` at line 135, `normalizeSvgForDataImage(recolourSankey(
  rendered.svg, chartCategories(theme)))`. The repaint happens before encoding, so the cached `src`
  already holds it, and the export copies it.
- **CSP-safe:** DOM parsing and serialization only. No `eval`, no inline script or style in the
  page, and the Mermaid security level stays `strict`.
- Alternative rejected: a regex on `fill="…"` attributes is weaker, since it would also match label
  text that spells a colour.

## Change 5: cache key (SwRS PERF-07 / DIAG-009)

- The key becomes `diagramKey({ ...themeVariables, themeCSS }, source)`. The 36 palette entries are
  in `themeVariables` already; `themeCSS` is added under its own name.
- The `initializedTheme` comparison that drives `mermaid.initialize` uses the same object, so a
  `themeCSS` change re-initializes Mermaid.
- `mermaidCache.ts` code is unchanged. Only its doc comment is updated to say that the key holds
  the palette and the diagram CSS.
- Tests (`test/page/modules/mermaidPreviewEntry.test.ts`):
  - a change of `--studio-textLink-foreground` alone redraws;
  - the same tokens again draw nothing (DIAG-005 S3 still holds);
  - a dark background puts the dark palette in `cScale0`.

## Change 6: HTML export parity

- The HTML export (`takeExportSnapshot`, `exportSnapshot.ts`) copies the page as shown:
  - the Mermaid `<img>` with its repainted `src`;
  - the Vega SVG, with `localizeChartReferences` rewriting gradient `url(...)` references.
  Parity is therefore automatic, and no export code changes.
- "Sphinx" export: `sphinx/conf.py` has no Mermaid or Vega extension, so there is no second
  renderer to align (`grep -ri "mermaid\|vega" sphinx/` finds nothing to change). The spec states
  this, and the coder confirms it with the grep in the PR.
- New tests, in the real Chromium chart page (`test/page/chartCsp.test.ts` / `chartPage.ts`):
  - a Vega-Lite heatmap's legend gradient, after the export snapshot, references a local
    `url(#…)`, and its stops are `[rampLow, accent]`;
  - a Mermaid `sankey-beta` image `src` holds the chart palette and no Tableau10 colour, and holds
    no `multiply`.

## Change 7: writing skill

- `skills/writing-for-markdown-okf-schema-studio/references/examples.md`: append a section
  "Charts and diagrams in theme colours" with the five copy-ready examples. None of them writes a
  colour (no hex, no `rgb(`, no `scheme`):
  - Vega-Lite heatmap (`rect` with a quantitative `color`);
  - Vega treemap (`treemap` transform);
  - Vega tree (`tree` transform with `linkpath`, which shows the muted links);
  - Mermaid `sankey-beta` (ASCII names);
  - Mermaid `treemap-beta`.
  Both Mermaid examples are marked "beta" in their heading.
- `SKILL.md` (158 lines, limit 160):
  - Change the Diagrams row (line 43) and the Charts row (line 44) in place, to say that colours
    follow the theme and to name the examples.
  - Merge the new limit into the existing PlantUML Limits bullet (line 151) or add it as one line:
    "Mermaid `sankey-beta`: node names in ASCII only (no accents, even quoted)".
  - The net change is at most +1 line, so the file stays at 160 lines or fewer after CR-527 and
    CR-528. Check the count at rebase.
- `test/core/render/writingSkill.test.ts` (CORE-073):
  - add `sankey-beta`, `treemap-beta` and the Vega fence to `FAMILIES`, so each example is
    rendered and checked;
  - add a test that the chart and diagram examples hold no hex colour, no `rgb(` and no `scheme`.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first. Changes to proposed SwRS only; no StRS change (DIAG-001 and DIAG-006 are approved
and untouched).

- **SwRS DIAG-005** (Mermaid colours follow the theme):
  - new S6: the palette diagrams (treemap, mindmap, timeline, kanban) take the chart palette, and
    treemap text is in the foreground;
  - new S7: Sankey nodes are repainted with the palette, links are not multiplied, and author
    colours are kept.
  - `@implements_req` on `mermaidTheme.ts`; `@tests_req` on the new tests.
- **SwRS DIAG-123** (charts themed): S1 gains the rows `heatmap`/`ramp` from the near-background
  colour to the accent, and `path`/`shape`/`rule` (Vega) in the muted colour.
- **SwRS DIAG-009** (cache): S2 says that the key holds the chart palette and the diagram CSS
  (the PERF-07 link stays).
- **SwRS DIAG-128** (export): S1 gains the heatmap legend gradient and the repainted Sankey. CR-527
  also edits S1; add rows, do not reword its text.
- Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Tests

- `test/page/modules/vegaChart.test.ts`:
  - LIGHT and DARK configs carry `range.heatmap` = `range.ramp` = `[rampLow, accent]`;
  - full Vega carries muted `path`/`shape`/`rule`, and Vega-Lite does not;
  - `rampLow` handles hex, `rgb()`/`rgba()`, transparent and unparsable input (fallback constants).
- New `test/page/modules/mermaidTheme.test.ts`, run in a DOM environment:
  - `recolourSankey` maps Tableau10 by index, keeps a non-Tableau10 colour, leaves a non-Sankey SVG
    unchanged, and returns the input on a parse error;
  - `mermaidThemeCss` holds the foreground and the opacities.
- `mermaidPreviewEntry.test.ts`: `cScale0`-`11`, `cScalePeer*` and `cScaleLabel*` are passed in
  light and dark, `themeCSS` is passed, plus the cache cases of Change 5.
- `themeTokens.test.ts`: `textLink-foreground` in `MERMAID_THEME_TOKENS`.
- `chartCsp.test.ts`: the Chromium cases of Change 6. The page raises no CSP violation with the
  Sankey and the treemap.
- `writingSkill.test.ts`: Change 7.

## Visual scenarios (`diagrams` group)

- New file `test/visual/chartThemeScenarios.ts`, registered like the other `*Scenarios.ts` files.
- Its fixture is generated (`generatedFixtures.ts`, `gen-chart-theme.md`) from the five examples in
  `references/examples.md`, read at build time, so the skill and the test cannot drift.
- Four scenarios, each on the same fixture:
  1. light theme;
  2. dark theme;
  3. HTML export (`exportHtml: true`, as in `exportHtmlScenarios.ts`), dark theme;
  4. Restricted Mode (`render: { trusted: false, restrictedReads: true }`, as in
     `readOnlyImagesScenarios.ts`), light theme.
- Ids: the next free `diagrams/vNN` at rebase time. `v22` is the highest on `0e7bcf5f`, and CR-527
  and CR-528 add their own ids; take the ids after theirs.
- Each scenario asserts, from the drawn SVG and not only the screenshot:
  - no near-black treemap rect;
  - no Tableau10 colour in the Sankey;
  - the heatmap's colours lie between `rampLow` and the accent.
- If Mermaid or Vega does not draw under `trusted: false`, stop and report it as an open point: do
  not widen Restricted Mode.

## Files shared with CR-527 (PR 561) and CR-528

| File or test | CR-527 | CR-528 | This CR | Rebase |
| --- | --- | --- | --- | --- |
| `src/page/modules/mermaidPreview.ts` | no | `showImage` (lines 98-105), a sizing call after the draw | theme variables (lines 72-95), line 135 | separate hunks |
| `src/page/modules/vegaPreview.ts` | no | sizing, aria-label | no | none |
| `src/page/modules/vegaChart.ts`, `chartTheme.ts`, `mermaidCache.ts` | no | no | yes | none |
| `exportSnapshot.ts` | `DIAGRAM_SELECTOR` | no | no | none |
| `SKILL.md` rows 43-45, Limits | yes | yes | rows 43-44, one Limits line | keep all; check the 160-line limit |
| `references/examples.md` | appends | appends | appends its own section | keep all sections |
| `writingSkill.test.ts` `FAMILIES` | adds excalidraw | edits | adds three fences | union of the lists |
| SwRS DIAG-128 S1 | rewords | checks | adds rows | keep CR-527's text, add rows |
| SwRS DIAG-123 | no | error scenarios | S1 rows | separate scenarios |
| `test/visual` diagrams ids, `gen-*` fixtures | adds | adds | adds (new file) | renumber after theirs |
| `test/shared/e2eGroups.ts` | diagrams scope | no | no | none |
| `CHANGELOG.md`, `requirements/tiers/log.md`, glossary | yes | yes | yes | keep every entry |

This CR touches no file that CR-527 creates (`diagramRuntime.ts`, `diagramStyles.ts`). Taken after
CR-528 in the stack, every conflict is an append or a separate hunk.

## Done when

| # | Criterion | Checked by |
| --- | --- | --- |
| 1 | Vega and Vega-Lite heatmaps and ramps go from `rampLow` to the accent, in light and dark | `vegaChart.test.ts`, visual 1-2 |
| 2 | Full Vega `path`/`shape`/`rule` are muted | `vegaChart.test.ts`, visual (tree) |
| 3 | Mermaid `cScale0`-`11` come from the chart palette; the treemap is not black in dark; its labels are in the foreground at 4.5:1 or more | `mermaidPreviewEntry.test.ts`, visual 2 |
| 4 | Sankey nodes use the palette, links are not multiplied, author colours are kept, and the CSP is clean | `mermaidTheme.test.ts`, `chartCsp.test.ts` |
| 5 | A theme colour change redraws; the same theme does not | `mermaidPreviewEntry.test.ts` (DIAG-005 S3, DIAG-009) |
| 6 | The HTML export shows the same colours | `chartCsp.test.ts`, visual 3 |
| 7 | Restricted Mode shows the same colours | visual 4 |
| 8 | Skill examples and limit present, with no hard-coded colour, and `SKILL.md` at 160 lines or fewer | `writingSkill.test.ts` |
| 9 | SwRS updated, `just requirements-update` clean, log entry added | `just requirements-lint` |
| 10 | `just preflight` passes (static stage on Windows; heavy CI jobs on the branch) | CI |

## Out of scope

- `range.ordinal` (stays `blues`), `diverging` ramps, and Mermaid `darkMode`.
- Other Mermaid diagram types beyond the `cScale` side effect named above (flowchart, sequence and
  others keep their current colours).
- PlantUML and Excalidraw colours.
- A Sphinx-side Mermaid or Vega render (none exists).
- Accented Sankey names: this is a Mermaid parser limit, documented, not fixed.

## Settled (CoS rulings allowed by `02-answers.md`)

1. **Ramp low end:** the background mixed with 10% of the accent, with the prototype's constants
   as fallback. It follows any theme, not only the two the prototype knew.
2. **Treemap labels in the foreground, with lighter tints (0.25/0.2).** This departs from the
   prototype; the reason is the contrast table above.
3. **Sankey repaint by Tableau10 index**, not by order of appearance: the colours stay stable and
   author colours are kept.
4. **Palette moved into `chartTheme.ts`**, so the Mermaid bundle does not pull in the Vega config.
5. **Mindmap, timeline and kanban take the palette** as a side effect of `cScale`. This is accepted
   and noted in the CHANGELOG.
6. **Visual fixture generated from the skill examples**, so the examples cannot drift.

## Open points

None blocking. To watch during the build:

- if Mermaid or Vega does not draw under `trusted: false`, the coder stops and reports (see
  "Visual scenarios");
- at rebase after CR-527 and CR-528: the visual ids and the `SKILL.md` line count (at most 160).
