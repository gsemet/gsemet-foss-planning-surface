# Charts and diagrams take the theme's colours (`chart-theme`)

Read [01-intent.md](01-intent.md) first. Every development rule is in the project constitution
(`.agents/constitution.md`) and the guidelines it links to; this spec does not restate them.

Round 3 of the spec: applies the Chief of Staff's rulings on critic 1 (`02-answers.md` item 5,
`work/critic-1.md`) and on critic 2 (item 6, `work/critic-2.md`).

## Base

`origin/main` at `0e7bcf5f` (fetched 2026-12-01). Versions: Vega 6.4.0, Vega-Lite 6.5.0, Mermaid
12.2.0. Line numbers below are at that commit. Mermaid file names are those of
`node_modules/mermaid/dist/chunks/mermaid.core/` at 12.2.0.

## What the code does today

- `src/page/modules/vegaChart.ts`:
  - `chartConfig` (line 109) sets `range: { category: categories, ordinal: { scheme: "blues" } }`.
    No `heatmap` or `ramp` is set, so Vega uses its default blue/viridis ramps.
  - `vegaMarkColours` (lines 35-44), used by full Vega only, paints `line`, `area`, `rect`,
    `symbol`, `arc` and `trail` with the accent. `path`, `shape` and `rule` keep the Vega default.
- `src/page/modules/chartTheme.ts`: `chartThemeFrom(read, backgroundColor, fontSize)` builds a
  `ChartTheme` from the page tokens. Dark means a background luminance below 0.18 (transparent
  counts as light). The accent fallback is `#2f6db5` (light) or `#6aa7e8` (dark). The palettes
  `LIGHT_CATEGORIES` and `DARK_CATEGORIES` (8 colours each) live in `vegaChart.ts`.
- `src/page/modules/mermaidPreview.ts`:
  - The theme variables (lines 72-82) are `primaryColor` (code-block background), text and line
    colours, border, secondary and tertiary colours, font. No `cScale*` and no `darkMode` are set.
  - Mermaid's `base` theme then derives `cScale0`-`11` from `primaryColor`, darkened by 25%. For a
    dark code-block grey this gives near-black, so the treemap is black in dark themes.
  - In light themes the same derivation gives light greys with dark text. This is inferred from
    Mermaid's theme code, not checked on a drawing.
  - `cScale<i>` is also read by mindmap, timeline, kanban and radar
    (`mindmap-definition-6OY57UG3.mjs`, `timeline-definition-JXYKGLGB.mjs`,
    `kanban-definition-FNSA4HC5.mjs`, `diagram-RJA3I4VV.mjs:281`).
  - The SVG is shown as a `data:` image (line 135), so page CSS does not reach inside it. Only the
    diagram's own `<style>` (Mermaid `themeCSS`) and the SVG text itself can change it.
  - `normalizeSvgForDataImage` (lines 42-44) rewrites `<br>` to `<br />`, which makes the SVG valid
    XML.
- Mermaid Sankey (`sankeyDiagram-SY24JHO5.mjs`):
  - node rects are filled from `nodeColors[id] ?? scaleOrdinal(schemeTableau10)(id)` (lines
    679-696);
  - links are gradients (`linkColor` defaults to `"gradient"`, `linearGradient` stops in
    `stop-color`, lines 726-730);
  - each `g.link` gets an inline `style="mix-blend-mode: multiply"` (line 725), and the diagram CSS
    also has `.link { stroke-opacity: 0.5; mix-blend-mode: multiply }` (lines 789-790);
  - the root carries `aria-roledescription="sankey"` (`mermaid.core.mjs:883`, the diagram type).
- Mermaid treemap (`diagram-CBK3MWTC.mjs`):
  - Sections are `rect.treemapSection` with the attributes `fill` = `cScale`,
    `fill-opacity="0.6"` and `stroke` = `cScalePeer`. An author's `classDef`/`style` goes into
    their inline `style` (lines 324-331).
  - Leaves are `rect.treemapLeaf` with `fill-opacity="0.3"` as an attribute and the author's style
    inline (lines 405-410).
  - Each label (`treemapLabel`, `treemapValue`, `treemapSectionLabel`, `treemapSectionValue`;
    lines 333-339, 384-390, 414-417, 469-472) gets an inline `style`. It starts with Mermaid's
    default `fill:<cScaleLabel>;` and then appends the author's label styles, with `color:`
    rewritten to `fill:`. `styles2String` (`chunk-UHW7PFBP.mjs` 57-66) writes every author style
    with `!important` (`fill:#00aa00 !important`), so the author's colour wins by `!important`, not
    by its place in the style.
  - The draw then calls d3 `.style(...)` on live label elements: on every `treemapValue`, and on
    every `treemapLabel` whose font shrinks or which is hidden (lines 418-458, 469-503). Chromium
    then writes the style again from the CSSOM, so one `fill` is left, in `rgb()` form:
    `font-size: 23px; fill: rgb(31, 31, 31);`, or with an author colour
    `fill: rgb(0, 170, 0) !important;` (seen by critic 2 in a Chromium drawing).
  - The diagram CSS has `.treemapLabel { fill: … }` and `.treemapValue { fill: … }` (lines
    549-556), which the inline style beats.
  - The root carries `aria-roledescription="treemap"` (`mermaid.core.mjs:630`, `id30 = "treemap"`).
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
- Add `background: string` to `ChartTheme`, always `#rrggbb`. `chartThemeFrom` fills it from the
  background it already receives (a computed `rgb(30, 30, 30)` form, as `getComputedStyle` gives),
  normalized.
  - **Fallback:** when that background is transparent or does not parse, `background` is `#ffffff`
    when the theme is light and `#1e1e1e` when it is dark. A transparent background always counts as
    light (`isDarkColor`), so it always gives `#ffffff`; `#1e1e1e` is reached only by an opaque dark
    colour the parser cannot read.
- `foreground` keeps its existing fallback (`#1f1f1f` light, `#e6e6e6` dark), and it is **the one
  foreground** of this CR: the label candidate of Change 3, the treemap label pass, and the contrast
  tables all use `theme.foreground`.
- Add `rampLow(theme): string`: the background mixed with the accent at 10%
  (`RAMP_LOW_ACCENT_SHARE = 0.1`, a named constant).
  - A small parser reads `#rgb`, `#rrggbb`, `#rrggbbaa`, `rgb()` and `rgba()`.
  - When the accent does not parse, or the received background was transparent or unparsable (so
    `background` holds its fallback), it falls back to the prototype's constants: `#eef3fa` (light)
    and `#262c35` (dark).
  - It returns `#rrggbb`. With the fallback accents and a white or `#1e1e1e` background it gives
    `#eaf0f8` and `#262c32`.
- Add `contrastRatio(a, b)` (WCAG relative luminance, the same parser) for Change 3.
- Add `labelColourOn(colour, theme): string` for Change 3. It returns the chosen candidate as
  `#rrggbb`, normalized.

No other caller changes: `vegaPreview.ts` still calls `chartThemeFrom`, and its cache key already
holds the whole theme, so the new `background` field enters the key for free.

## Change 2: Vega ramps and muted links (`vegaChart.ts`)

- `chartConfig`: `range: { category, ordinal: { scheme: "blues" }, heatmap: [low, accent],
  ramp: [low, accent] }`, with `low = rampLow(theme)`. Both Vega-Lite and full Vega get it, since
  both configs spread `chartConfig`. `ordinal` is left as it is (out of scope).
- `vegaMarkColours` (full Vega only, as the other mark colours): add `path: { stroke: muted }`,
  `shape: { stroke: muted }`, `rule: { stroke: muted }`. Vega-Lite already colours rules from its
  own config and is not changed.
- A colour, scheme or `config.range` written in the spec still wins: these are `config` defaults,
  as today (tested in Done when, row 11).

## Change 3: Mermaid colours from the chart palette (`mermaidPreview.ts`)

- Build `const theme = chartThemeFrom((name) => themeVariable(name, ""), bodyBackground,
  fontSize)`.
  - The wrapper keeps the existing system-colour-keyword filter of `themeVariable`, and returns
    `""` when a token is unset, as `chartThemeFrom` expects.
  - `bodyBackground` is the body's computed `backgroundColor`, as in `vegaPreview.ts`.
- Add to the theme variables, for `i` in 0..11, with `c = chartCategories(theme)[i % 8]`:
  - `cScale<i>` and `cScalePeer<i>` = `c`;
  - `cScaleLabel<i>` = the label colour for `c`, as described below.
  - Mermaid's `base` theme re-applies given variables after it derives its own
    (`chunk-DSNLSHJZ.mjs` 552-564), so these values stay as given.
- Do not pass `darkMode`: it would change how Mermaid derives every other colour, which is out of
  scope.

### Label colour on each palette colour

`cScaleLabel<i>` is used for text drawn on solid `cScale` fills: mindmap, timeline and kanban
sections, and radar. It is the candidate with the highest `contrastRatio` against `c`, chosen at
run time by `labelColourOn(c, theme)` in `chartTheme.ts`. The candidates are:

- white (`#ffffff`);
- the foreground;
- the editor background.

"Foreground" and "background" are `theme.foreground` and `theme.background` (Change 1). In light
themes the background is white, so this is the ruling's "white or the foreground". In dark themes
the ruling's two candidates fail on the dark palette: white is at most 3.07:1, and the foreground
(`#e6e6e6`) at most 2.46:1. Both maxima are on VS Code's dark accent `#3794ff`; on the palette with
the fallback accent they are 2.86 and 2.29. The editor background is therefore the third candidate.
See "Settled", point 7.

Measured ratios with the `chartThemeFrom` fallbacks, the same values as the treemap table below
(light: accent `#2f6db5`, foreground `#1f1f1f`, background `#ffffff`; dark: accent `#6aa7e8`,
foreground `#e6e6e6`, background `#1e1e1e`):

| Index | Light colour | Label | Ratio | Dark colour | Label | Ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 0 (accent) | `#2f6db5` | white | 5.28 | `#6aa7e8` | background | 6.59 |
| 1 | `#d9822b` | foreground | 5.63 | `#f0a85c` | background | 8.30 |
| 2 | `#3f9a68` | foreground | 4.74 | `#6fcf97` | background | 8.77 |
| 3 | `#b6455f` | white | 5.24 | `#e57a93` | background | 5.98 |
| 4 | `#7a5ab8` | white | 5.27 | `#a78bda` | background | 5.83 |
| 5 | `#2e9aa6` | foreground | 4.94 | `#5cc8d4` | background | 8.47 |
| 6 | `#a08a1f` | foreground | 4.83 | `#d8c35a` | background | 9.43 |
| 7 | `#6b7280` | white | 4.83 | `#9ca3af` | background | 6.57 |

- Every ratio is at least 4.5:1, the lowest being 4.74. With VS Code's default accents in place of
  the fallbacks, index 0 gives `#006ab1` light: white 5.68, and `#3794ff` dark: background 5.43.
- An accent the theme sets itself is not bounded; the best candidate is still taken.
- The treemap does not use these labels: its text sits on light tints and takes the foreground
  (next section).
- Visible side effect, accepted: mindmap, timeline, kanban and radar take the chart palette. In
  dark themes this fixes their near-black sections. In light themes their sections change from
  light greys (inferred, see above) to palette colours, with labels at 4.5:1 or more. The CHANGELOG
  line names the four diagram types.
- `--studio-textLink-foreground` (the accent) is now read by Mermaid. Add `textLink-foreground` to
  `MERMAID_THEME_TOKENS` in `test/core/preview/themeTokens.test.ts` (DIAG-005 S1/S2 check that
  each token is in the token map).

### Treemap: readable labels, and the author's colours still win

Each mechanism below was checked in the installed Mermaid 12.2.0 source (see "What the code does
today"). No rule uses `!important`.

- **Tints, by a plain stylesheet rule.** A constant `themeCSS` (new module
  `src/page/modules/mermaidTheme.ts`, function `mermaidThemeCss()`) holds:

  ```css
  rect.treemapSection { fill-opacity: 0.25; }
  rect.treemapLeaf { fill-opacity: 0.2; }
  ```

  - Mermaid writes `fill-opacity` as a presentation attribute, which any stylesheet rule beats.
  - An author's `fill-opacity` in `classDef`/`style` is inline, so it still beats the rule.
  - `themeCSS` is passed to `mermaid.initialize` next to `themeVariables`. Mermaid compiles it into
    the SVG's own `<style>` without sanitizing it (only directives are sanitized), so no page style
    is added and the CSP is unchanged.

- **Label colour, by the post-draw pass (not by a stylesheet rule).** A plain rule cannot work:
  Mermaid's default label `fill` is inline, and an inline style beats any rule that has no
  `!important`. So the label colour is set in the same post-draw pass as the Sankey (Change 4):
  - `recolourTreemapLabels(svg, foreground, xml)` runs only when the root carries
    `aria-roledescription="treemap"`. `foreground` is `theme.foreground`.
  - It visits the elements with the class `treemapLabel`, `treemapValue`, `treemapSectionLabel` or
    `treemapSectionValue`. In each one's inline `style`, it rewrites **every** `fill` declaration
    that has no `!important` to `fill: <foreground>`, whatever the value's form (`#hex`, `rgb()`),
    with or without spaces around `:` and `;`.
  - It keeps **every** `fill` declaration that has `!important`: Mermaid writes an author's style
    only that way (`styles2String`), so the author's colour wins. No value compare is made, so an
    author's `color: white` is kept even when it equals a label candidate.
  - The rewrite is a pure string function, `rewriteDefaultFills(style, foreground): string`,
    tested directly (Tests).

- **Contrast of the foreground on the tints**, computed over the 8 palette colours (minimum), with
  the `chartThemeFrom` fallbacks (`#ffffff`/`#1f1f1f` light, `#1e1e1e`/`#e6e6e6` dark), the leaf
  drawn over its section:

  | Opacities (section / leaf) | Light, section | Light, leaf | Dark, section | Dark, leaf |
  | --- | --- | --- | --- | --- |
  | Mermaid's 0.6 / 0.3 | 6.46 | 5.21 | 3.14 | 2.42 |
  | This spec's 0.25 / 0.2 | 11.49 | 9.07 | 7.46 | 5.07 |

  The lighter tints are what keep the dark-theme leaves at 4.5:1 or more.

- An author's `classDef`/`style` fill, stroke, opacity and label `color` all still win (Done when,
  row 11).

## Change 4: Sankey links and nodes

Both run in the post-draw pass in `mermaidTheme.ts`. All of its functions take the XML parser and
serializer as a parameter:

```ts
interface SvgNode {
  getAttribute(name: string): string | null;
  setAttribute(name: string, value: string): void;
}
interface SvgDoc { querySelectorAll(selector: string): Iterable<SvgNode> }
interface SvgXml { parse(svg: string): SvgDoc | null; serialize(doc: SvgDoc): string }
```

- **Lazy browser default.** `browserSvgXml` creates `new DOMParser()` inside `parse` and
  `new XMLSerializer()` inside `serialize`, at each call, never when the module loads: the Node
  `entryHarness` loads `mermaidPreview.ts`, where neither exists. `parse` calls
  `parseFromString(svg, "image/svg+xml")` and returns `null` when the result holds a
  `parsererror`.
- **The DOM surface is limited** to the three calls above: `querySelectorAll` with a plain selector
  (a class such as `.treemapLabel`, or a tag such as `rect`, `stop` or `g.link`), `getAttribute` and
  `setAttribute`. The passes use nothing else: no traversal, no `style` property, no
  `textContent`.
- **The colour and style rewrites are pure string functions**, tested directly:
  `rewriteDefaultFills(style, foreground)` (treemap), `blendNormal(style)` (`mix-blend-mode:
  multiply` to `normal`) and `mapTableau(colour, categories)` (one colour to the palette, or
  unchanged).
- The unit test's stub implements only `SvgXml` over a small array of records (a selector match and
  an attribute map). No DOM library is added (constitution, section 5).

**`recolourSankey(svg, categories, xml)`:**

- It runs only when the root carries `aria-roledescription="sankey"` (a string test before any
  parse). Any other diagram is returned unchanged. When `xml.parse` returns `null`, it returns the
  input unchanged.
- **Nodes:** it maps each Tableau10 colour (`#4e79a7`, `#f28e2c`, `#e15759`, `#76b7b2`, `#59a14f`,
  `#edc949`, `#af7aa1`, `#ff9da7`, `#9c755f`, `#bab0ab`, a named constant in the order of d3's
  `schemeTableau10`) at index `i` to `categories[i % categories.length]`.
  - It applies the map to node `rect` `fill`, gradient `stop` `stop-color` and link `path`
    `stroke`, ignoring case.
  - A colour that is not in Tableau10 (an author's `nodeColors`) is left as it is.
  - Mapping by Tableau10 index, rather than by order of appearance as the prototype does, keeps
    author `nodeColors` (see Known issues for the edges).
- **Links:** it rewrites the inline `mix-blend-mode: multiply` of each `g.link` to
  `mix-blend-mode: normal` (`blendNormal`).
  - The inline style beats Mermaid's `.link { mix-blend-mode: multiply }` rule, so no CSS rule is
    needed.
  - `stroke-opacity` stays at Mermaid's 0.5. `linkColor` stays at its `"gradient"` default; it is
    not set explicitly.
- **Labels** already take Mermaid's `primaryTextColor` through the root `fill`; this CR does not
  change it (its fallback stays `#1f1f1f`, DIAG-005 S4). Every colour this CR computes uses
  `theme.foreground` (Change 1).

**Where:**

- `repaintMermaidSvg(svg, { categories, foreground }, xml = browserSvgXml)` runs
  `recolourSankey` or `recolourTreemapLabels` by the root's role.
- In `mermaidPreview.ts` at line 135:
  `encodeURIComponent(repaintMermaidSvg(normalizeSvgForDataImage(rendered.svg), …))`.
- The pass runs after the `<br>` fix-up, so a Mermaid `<br>` cannot make the XML parse fail and
  skip the repaint without a word.
- It runs before encoding, so the cached `src` already holds it, and the export copies it.

**CSP-safe:** `DOMParser` builds an inert document (no script runs, no style applies), and
`XMLSerializer` returns a string that stays in a `data:` image (`img-src data:` is already
allowed). There is no `eval`, no page style, and the Mermaid security level stays `strict`.

Alternative rejected: a regex on `fill="…"` attributes is weaker, since it would also match label
text that spells a colour.

## Change 5: cache key (SwRS DIAG-009; PERF-07 in the code comments)

- The key becomes `diagramKey({ ...themeVariables, themeCSS }, source)`. The 36 palette entries are
  in `themeVariables` already; `themeCSS` is added under its own name. The foreground used by the
  treemap pass is `theme.foreground`. It is read from the same token as `primaryTextColor`
  (`--studio-editor-foreground`), which is already in the key, and its light/dark fallback follows
  the `cScaleLabel` values, which are in the key too.
- The `initializedTheme` comparison that drives `mermaid.initialize` uses the same object, so a
  `themeCSS` change re-initializes Mermaid.
- `mermaidCache.ts` code is unchanged. Only its doc comment is updated to say that the key holds
  the palette and the diagram CSS.
- Tests (`test/page/modules/mermaidPreviewEntry.test.ts`):
  - a change of `--studio-textLink-foreground` alone redraws;
  - the same tokens again draw nothing (DIAG-005 S3 still holds);
  - a dark background puts the dark palette in the variables, checked on `cScale1` = `#f0a85c`
    (`cScale0` is the accent, not the palette's first colour).
- The fake render in that harness returns a non-Sankey, non-treemap SVG, so the repaint returns it
  unchanged without parsing. Sankey and treemap cases stay out of that file: they are covered by
  `mermaidTheme.test.ts` (stub) and `chartCsp.test.ts` (Chromium).

## Change 6: HTML export parity

- The HTML export (`takeExportSnapshot`, `exportSnapshot.ts`) copies the page as shown:
  - the Mermaid `<img>` with its repainted `src`;
  - the Vega SVG, with `localizeChartReferences` rewriting gradient `url(...)` references.
  Parity is therefore automatic, and no export code changes.
- "Sphinx" export: `sphinx/conf.py` has no Mermaid or Vega extension, so there is no second
  renderer to align (`grep -ri "mermaid\|vega" sphinx/` finds nothing to change). The coder
  confirms it with the grep in the PR.
- New tests, in the real Chromium chart page (`test/page/chartCsp.test.ts` / `chartPage.ts`,
  `runtime: "mermaid"` for the Mermaid cases). They cover the real `DOMParser`/`XMLSerializer` path:
  - a Vega-Lite heatmap's legend gradient, after the export snapshot, references a local
    `url(#…)`. Its first stop is `rampLow` and its last stop is the accent, both normalized to
    `#rrggbb` (Vega-Lite interpolates in HCL, samples several stops and may write `rgb()`);
  - a Mermaid `sankey-beta` image `src` holds the chart palette, no Tableau10 colour, and no
    `multiply`;
  - a Mermaid `treemap-beta` image `src` has its default labels in the foreground. This is checked
    on a `treemapValue` and a `treemapLabel` (both rewritten by Chromium to `rgb()`) and on a
    `treemapSectionLabel`. A node with an author `classDef` (`fill` and `color`) keeps both.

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
- `SKILL.md`: the test counts `split("\n").length`, which is 159 today, out of a limit of 160.
  CR-527, CR-528 and CR-535 also edit this file. This CR adds **no line**:
  - change the Diagrams row (line 43) and the Charts row (line 44) in place, to say that colours
    follow the theme and to point to the examples;
  - fold the limit into the PlantUML Limits bullet (line 151), which becomes a "Diagrams:" bullet:
    "Diagrams: built-in PlantUML has no URL includes and no standard library
    (`!include <C4/...>`); Mermaid `sankey-beta` node names are ASCII only (no accents, even
    quoted)". It stays one line.
- `test/core/render/writingSkill.test.ts` (CORE-073):
  - add `sankey-beta`, `treemap-beta` and the Vega fence to `FAMILIES`, so each example is
    rendered and checked;
  - add a test that the `mermaid`, `vega` and `vega-lite` fences of the new examples section hold
    no hex colour, no `rgb(` and no `scheme`. It is limited to that section, since
    `references/svg.md` mentions `rgb()` in prose.

## Requirements

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first. Changes to proposed SwRS only; no StRS change (DIAG-001 and DIAG-006 are approved
and untouched).

- **SwRS DIAG-005** (Mermaid colours follow the theme):
  - S4 (fallbacks) gains the new fallback colours Mermaid now uses, all from `chartThemeFrom`: the
    accent `#2f6db5` (light) / `#6aa7e8` (dark), which becomes `cScale0`; the background `#ffffff`
    / `#1e1e1e` (Change 1), a label candidate; and the foreground `#1f1f1f` / `#e6e6e6`, used for
    labels. The two 8-colour palettes are
    constants, not fallbacks; S6 lists them.
  - New S6: the palette diagrams (treemap, mindmap, timeline, kanban, radar) take the chart
    palette. Each `cScaleLabel` is the candidate (white, foreground, editor background) with the
    highest contrast, at least 4.5:1 with the default VS Code tokens. Treemap text is in the
    foreground. An author's `classDef`/`style` fill, opacity and label `color` still win.
  - New S7: Sankey nodes are repainted with the palette, links are not multiplied, and author
    `nodeColors` are kept.
  - `@implements_req` on `mermaidTheme.ts` and on `labelColourOn`; `@tests_req` on the new tests.
- **SwRS DIAG-123** (charts themed): S1 gains the rows `heatmap`/`ramp` from the near-background
  colour to the accent, and `path`/`shape`/`rule` (Vega) in the muted colour.
- **SwRS DIAG-009** (cache): S2 says that the key holds the chart palette and the diagram CSS.
- **SwRS DIAG-128** (export): S1 gains rows for the heatmap legend gradient and the repainted
  Sankey. CR-527 and CR-535 also add rows to S1 (an Excalidraw drawing, a draw.io drawing); keep
  all rows.
- Known issues (below) go into DIAG-005 S7 as a note, or into the known-issues file the okfreq
  guidelines name.
- Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Tests

- `test/page/modules/vegaChart.test.ts`:
  - LIGHT and DARK configs carry `range.heatmap` = `range.ramp` = `[rampLow, accent]`;
  - full Vega carries muted `path`/`shape`/`rule`, and Vega-Lite does not;
  - `rampLow` handles hex, `rgb()`/`rgba()`, transparent and unparsable input (fallback constants);
  - a spec's own `config.range.heatmap` wins over the theme (the config merge order).
- `test/page/modules/chartTheme.test.ts` (or the existing chart theme tests): `contrastRatio`, and
  `labelColourOn` giving the label of each row of the table in Change 3, each at least 4.5:1.
- New `test/page/modules/mermaidTheme.test.ts`, in Node with the limited `SvgXml` stub of Change 4
  (no DOM library):
  - `recolourSankey` maps Tableau10 by index, keeps a non-Tableau10 colour, rewrites `multiply` to
    `normal`, leaves a non-Sankey SVG unchanged without calling `parse`, and returns the input when
    `parse` gives `null`;
  - `rewriteDefaultFills`, on the three styles critic 2 drew:
    - the raw section style `...fill:#ffffff; ...;fill:#00aa00 !important` becomes
      `...fill: <fg>; ...;fill:#00aa00 !important`;
    - the CSSOM-rewritten `font-size: 23px; fill: rgb(31, 31, 31);` gets `fill: <fg>`;
    - the CSSOM-rewritten `fill: rgb(0, 170, 0) !important;` is kept as it is;
  - `recolourTreemapLabels` applies it to the four label classes only;
  - `browserSvgXml` can be imported in Node without throwing (lazy creation);
  - `mermaidThemeCss` holds the two opacities and no `!important`.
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
  4. Restricted Mode, light theme: `render: { trusted: false, restrictedReads: true }`. This is the
     first visual scenario to use `trusted: false`; `renderFixtures.ts` (lines 158 and 178)
     supports it, and `readOnlyImagesScenarios.ts` is the model for `restrictedReads: true`. The
     Mermaid and Vega bundles are injected whatever `allowExternalScripts` says (`webview.ts`
     316-332), so the scenario is expected to draw.
- Ids: the next free `diagrams/vNN` at rebase time. `v22` is the highest on `0e7bcf5f`, and CR-527,
  CR-528 and CR-535 add their own ids; take the ids after theirs.
- Each scenario asserts, from the drawn SVG and not only the screenshot:
  - **no near-black treemap rect**: no treemap `rect` whose fill, composed with its opacity over the
    page background, has a relative luminance below 0.03;
  - **no Tableau10 colour** in the Sankey;
  - **heatmap between the endpoints**: every heatmap cell's relative luminance lies between those
    of `rampLow` and the accent (inclusive, 0.01 tolerance), and the legend's first and last stops
    are `rampLow` and the accent (normalized).
- If Mermaid or Vega does not draw under `trusted: false`, stop and report it as an open point: do
  not widen Restricted Mode.

## Files shared with CR-527 (PR 561), CR-528 and CR-535

| File or test | CR-527 | CR-528 | CR-535 | This CR | Rebase |
| --- | --- | --- | --- | --- | --- |
| `src/page/modules/mermaidPreview.ts` | no | `showImage` (lines 98-105), a sizing call after the draw (near line 140) | no | theme variables (lines 72-95), line 135 | lines 72-95 are a separate hunk; **line 135 sits next to CR-528's call at line 140: expect a small conflict**, keep both |
| `src/page/modules/vegaPreview.ts` | no | sizing, aria-label | no | no | none |
| `vegaChart.ts`, `chartTheme.ts`, `mermaidCache.ts` | no | no | no | yes | none |
| `exportSnapshot.ts` | `DIAGRAM_SELECTOR` | no | check its spec | no | none |
| `SKILL.md` Diagrams row (line 43) | in place | in place | in place | in place | **same-line conflict, four CRs**: merge every CR's text into the one row |
| `SKILL.md` Charts row (44), Limits (151) | row 45, a Limits bullet | rows 44-45 | no | row 44, line 151 in place | merge texts; the line count stays at 160 or fewer, and this CR adds none |
| `references/examples.md` | appends | appends | appends | appends its own section | keep all sections |
| `writingSkill.test.ts` `FAMILIES` | adds excalidraw | edits | adds `drawio` | adds three fences | union of the lists |
| SwRS DIAG-128 S1 | adds an Excalidraw row | checks | adds a draw.io row | adds rows | keep every row |
| SwRS DIAG-123 | no | error scenarios | no | S1 rows | separate scenarios |
| `test/visual` diagrams ids, `gen-*` fixtures | adds | adds | adds | adds (new file) | renumber after theirs |
| `test/shared/e2eGroups.ts` | diagrams scope | no | diagrams scope | no | none |
| `CHANGELOG.md`, `requirements/tiers/log.md` | yes | yes | yes | yes | keep every entry |

This CR adds no glossary term and touches no file that CR-527 creates (`diagramRuntime.ts`,
`diagramStyles.ts`). Taken after CR-528 in the stack, the conflicts are the two flagged in bold, plus
appends.

## Done when

| # | Criterion | Checked by |
| --- | --- | --- |
| 1 | Vega and Vega-Lite heatmaps and ramps go from `rampLow` to the accent, in light and dark | `vegaChart.test.ts`, visual 1-2 |
| 2 | Full Vega `path`/`shape`/`rule` are muted | `vegaChart.test.ts`, visual (tree) |
| 3 | Mermaid `cScale0`-`11` come from the chart palette; the treemap is not near-black in dark; its labels are in the foreground at 4.5:1 or more | `mermaidPreviewEntry.test.ts`, `chartCsp.test.ts`, visual 2 |
| 4 | Each `cScaleLabel` reaches 4.5:1 or more on its palette colour (the table in Change 3) | `chartTheme.test.ts` |
| 5 | Sankey nodes use the palette, links are not multiplied, and the CSP is clean | `mermaidTheme.test.ts` (stub), `chartCsp.test.ts` (Chromium) |
| 6 | A theme colour change redraws; the same theme does not | `mermaidPreviewEntry.test.ts` (DIAG-005 S3, DIAG-009) |
| 7 | The HTML export shows the same colours | `chartCsp.test.ts`, visual 3 |
| 8 | Restricted Mode shows the same colours | visual 4 |
| 9 | Skill examples and limit present, with no hard-coded colour; `SKILL.md` gains no line | `writingSkill.test.ts` |
| 10 | SwRS updated, `just requirements-update` clean, log entry added | `just requirements-lint` |
| 11 | Author colours still win: a treemap node's `classDef` `fill` and label `color`, a Vega spec's own `config.range.heatmap`, a Sankey `nodeColors` entry | `chartCsp.test.ts` (treemap), `vegaChart.test.ts`, `mermaidTheme.test.ts` |
| 12 | No `!important` in `themeCSS` | `mermaidTheme.test.ts` |
| 13 | `just preflight` passes (static stage on Windows; heavy CI jobs on the branch) | CI |

## Out of scope

- `range.ordinal` (stays `blues`), `diverging` ramps, and Mermaid `darkMode`.
- Mermaid diagram types other than those reading `cScale` (treemap, mindmap, timeline, kanban,
  radar) and the Sankey: flowchart, sequence and the others keep their current colours.
- PlantUML, Excalidraw and draw.io colours.
- A Sphinx-side Mermaid or Vega render (none exists).
- Accented Sankey names: this is a Mermaid parser limit, documented, not fixed.

## Known issues

- **Sankey, author colour equal to a Tableau10 colour:** an author `nodeColors` entry that is
  exactly one of the ten Tableau10 colours is repainted like a default colour.
- **Sankey with more than 8 nodes:** the 10-to-8 fold repeats colours unevenly. Node 9 gets
  node 1's colour, and node 10 node 2's. From node 11 on, d3's own Tableau10 cycle repeats, so node
  11 again gets node 1's colour.

## Settled (CoS rulings, `02-answers.md` items 4 and 5)

1. **Ramp low end:** the background mixed with 10% of the accent, with the prototype's constants
   as fallback. It follows any theme, not only the two the prototype knew.
2. **Treemap labels in the foreground, with lighter tints (0.25/0.2).** This departs from the
   prototype; the reason is the contrast table above.
   - The tints are plain stylesheet rules.
   - The label colour is set by the post-draw pass, because a plain rule cannot beat Mermaid's
     inline default (checked in Mermaid 12.2.0).
   - The pass rewrites every label `fill` without `!important` and keeps every one with it. Mermaid
     writes the author's style only with `!important`, which is why the author's colour wins, not
     its place in the style (ruling 6, critic 2).
   - `themeCSS` has no `!important` (ruling B1).
3. **Sankey repaint by Tableau10 index**, not by order of appearance: author `nodeColors` are kept.
   The edges are listed in Known issues.
4. **Palette moved into `chartTheme.ts`**, so the Mermaid bundle does not pull in the Vega config.
5. **Mindmap, timeline, kanban and radar take the palette** as a side effect of `cScale`. Each
   label colour is chosen per palette colour, at 4.5:1 or more (ruling B2). The CHANGELOG notes it.
6. **Visual fixture generated from the skill examples**, so the examples cannot drift.
7. **Dark label candidate:** ruling B2 names white or the foreground. On the dark palette white
   stays at 3.07:1 or less, and the foreground (`theme.foreground`, fallback `#e6e6e6`, the value of
   the tables) at 2.46:1 or less. So the editor background is added as a third candidate, as
   critic 1 proposed. In
   light themes the result is exactly the ruling's.
8. **Post-draw pass takes the XML parser and serializer as a parameter**, created lazily in the
   browser default, with a stub limited to `querySelectorAll`/`getAttribute`/`setAttribute` in the
   unit test and the real path in Chromium. No DOM library is added (ruling B3).

## Open points

None blocking. To watch during the build:

- if Mermaid or Vega does not draw under `trusted: false`, the coder stops and reports (see
  "Visual scenarios");
- at rebase after CR-527, CR-528 and CR-535: the visual ids, the four-way `SKILL.md` line 43
  merge (at most 160 lines), and the `mermaidPreview.ts` line 135/140 conflict with CR-528.
