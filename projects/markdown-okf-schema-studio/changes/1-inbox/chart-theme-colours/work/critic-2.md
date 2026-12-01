# Spec critic, round 2 (2026-12-01)

Read: 01-intent.md, 02-answers.md, work/critic-1.md, 03-change-spec.md (round 2). Checked against
origin/main 0e7bcf5f (fetched, equal to HEAD) and node_modules at Mermaid 12.2.0, Vega 6.4.0,
Vega-Lite 6.5.0. I also drew a treemap and a Sankey with the installed `mermaid.min.js` in
Playwright Chromium (`securityLevel: "strict"`, theme `base`, a `classDef hot fill:#ff0000,color:#00aa00`
on one section and one leaf). I compiled a Vega-Lite heatmap with the proposed config.

Rulings of item 5: all applied. That covers B1 (no `!important`, tints as plain rules, and an
acceptance row for author colours), B2 (a label for each colour, the ratio table, radar, and "inferred"
for light) and B3 (parser and serializer as a parameter, a stub, Chromium). It also covers every
non-blocking point: SKILL.md net 0, the overlap table, PERF-07 as a tag, `cScale1`, the heatmap first
and last stops, the Restricted Mode reference, the reader wrapper, S4, the scope of the no-colour test,
the order after `<br>`, and the Sankey edges in Known issues.

Verified and correct:
- Sankey: the inline `style="mix-blend-mode: multiply;"` on `g.link`, set by d3 `.style()`, is seen
  in the drawing. The `.link` CSS rule, `aria-roledescription="sankey"` and lower-case Tableau10
  `fill` on the node rects are there too. The `multiply` to `normal` rewrite of the inline style is
  right. The inline value beats the non-important `.link` rule, so no CSS is needed.
- Treemap: `aria-roledescription="treemap"` is on the root. `fill-opacity` is an attribute on
  `rect.treemapSection` and `rect.treemapLeaf`, so the plain `themeCSS` rule beats it. `themeCSS`
  goes through `new CSSStyleSheet().replaceSync` (mermaid.core.mjs 1168-1174) and the `#id`
  namespace. Only directives are sanitized.
- Label table: I recomputed all 16 ratios and both fallback accents, and they match. The editor
  background as the third label colour in dark (Settled 7) is right and needed. Against the dark
  palette, white is at most 3.07 and `#cccccc` at most 1.91, while the background is at least 5.43.
  `bodyBackground` is the editor background (`previewStyles.ts` 45-46).
- Vega-Lite 6.5.0 gives a rect with quantitative colour `range: "heatmap"` and `interpolate: "hcl"`.
  The theme's `heatmap`/`ramp` reach the compiled `config.range`, and a spec's own
  `config.range.heatmap` replaces it. Vega 6.4.0 defaults are `path`/`shape` stroke `#4c78a8`, `rule`
  `black`, `heatmap` `yellowgreenblue` and `ramp` `blues` (vega-parser.js 3603-3614, 3767-3771).

Blocking: 1.

## Blocking

1. **`recolourTreemapLabels` misses the value labels and shrunk leaf labels, and its "author wins"
   reason is wrong.** The spec rewrites "the first `fill:`" only when its value equals one of the
   `cScaleLabel` strings given to Mermaid, and says the author's colour "still wins because it comes
   later". In Mermaid 12.2.0 neither holds:
   - Every author style is written with `!important`: `styles2String`, chunk-UHW7PFBP.mjs 57-66.
     Drawn: `...;fill:#00aa00 !important`. The author's colour wins because of `!important`, not
     because of its place in the style.
   - The draw calls d3 `.style("font-size", ...)` on live elements: every `treemapValue`, and every
     `treemapLabel` whose font shrinks or which is hidden (diagram-CBK3MWTC.mjs 418-458, 469-503).
     Chromium then writes the style again from the CSSOM. Only one `fill` is left, and its colour is
     in `rgb()` form. Drawn: `font-size: 23px; fill: rgb(31, 31, 31);` and, with the author's
     colour, `fill: rgb(0, 170, 0) !important;`. On a default three-leaf treemap every value label
     was shrunk this way.
   - So a string compare against `#ffffff` or `#1f1f1f` fails, and these labels keep `cScaleLabel`.
     That means white text on a 0.2 tint in light, and editor-background text on a dark tint in
     dark: the unreadable text this CR removes. If the compare is made to normalize colours, the
     single remaining `fill` can be the author's. An author `color:white` in light then equals a
     label candidate and is lost.
   Fix: in each of the four label classes, rewrite every `fill` declaration that has no `!important`,
   whatever its form (`#hex` or `rgb()`, with or without spaces). Keep every `!important` one, since
   that is the author's. The "only when the value is a `cScaleLabel`" condition is then not needed.
   Correct the reason given in Change 3 and in Settled 2. Unit cases for `mermaidTheme.test.ts`:
   - the raw section style `...fill:#ffffff; ...;fill:#00aa00 !important`;
   - the rewritten `fill: rgb(31, 31, 31);`;
   - the rewritten `fill: rgb(0, 170, 0) !important;`, which is kept.
   The Chromium treemap case of Change 6 should assert on a `treemapValue`, not only a
   `treemapLabel`.

## Non-blocking

- **Critic 1's B1 premise was partly wrong.** A stylesheet `!important` does not beat an inline
  `!important`. Because Mermaid's author styles are inline `!important`, a `themeCSS` rule such as
  `.treemapLabel, .treemapValue, ... { fill: <fg> !important }` would also have left the author's
  colour winning. The ruling stands, and the fixed post-draw pass is fine. This is for the record
  only.
- **Background fallback.** S4 names a background fallback, `#ffffff` / `#1e1e1e`, but Change 1 does
  not define it: `background` is "filled from the background it already receives". When the body
  background is transparent or does not parse, `labelColourOn` would compare against an unparsable
  colour. Define the fallback in Change 1 (a transparent background counts as light, so `#ffffff`
  there), and say what form `labelColourOn` returns. Computed backgrounds come as `rgb(30, 30, 30)`.
- **Two foregrounds.** The treemap pass uses `primaryTextColor`, whose fallback is `#1f1f1f` in
  every theme. `labelColourOn` uses `theme.foreground`, whose dark fallback is `#e6e6e6`. These
  differ only when `--studio-editor-foreground` is unset. Use one of them in both places.
  Settled 7's "foreground at most 2.46" is the `#e6e6e6` figure; with the table's `#cccccc` it is
  1.91.
- **`browserSvgXml` must be lazy.** The Node `entryHarness` loads `mermaidPreview.ts`, so call
  `new DOMParser()` and `new XMLSerializer()` inside `parse`/`serialize`, not when the module
  loads.
- **Stub size.** `parse` returns a `Document`, so the stub must act as one. Name the small DOM
  surface the functions may use (for example `querySelectorAll` on a class selector,
  `getAttribute`, `setAttribute`). Alternatively, make the style and colour rewrites pure string
  functions and unit test them directly. Otherwise the "small stub" grows into a DOM library.
