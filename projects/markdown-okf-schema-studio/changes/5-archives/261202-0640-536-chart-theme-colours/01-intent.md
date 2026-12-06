# Charts and diagrams take the theme's colours

The owner's request (`intake/request.md`, approved "Magnifique" in `02-answers.md`) and the
prototype (`evidence/charts-theme-proto.html`). Charts and diagrams already read the theme for
their text, grid and first colour, but some of their colours stay fixed:

- the Vega and Vega-Lite colour ramps (heatmaps, gradients) use the Vega default blues;
- in full Vega, links and shapes (`path`, `shape`, `rule`, for example the edges of a tree) keep
  the Vega default grey-blue;
- Mermaid's per-section colours (`cScale0`-`cScale11`) are computed from the code-block background.
  In a dark theme they come out almost black, so a Mermaid treemap is black;
- Mermaid's Sankey draws its nodes with the fixed Tableau10 palette, and its links are multiplied
  over the page, which muddies them on a dark background.

Wanted (`02-answers.md`): this CR in batch-11, tonight.

- Vega `range.heatmap` and `range.ramp` go from a near-background colour to the accent.
- Vega `path`, `shape` and `rule` take the muted colour.
- Mermaid `cScale0`-`11` come from the chart palette.
- Sankey links keep their gradient without `mix-blend-mode: multiply`, and Sankey nodes are
  repainted with the chart palette after the draw. Both are CSP-safe.
- The Mermaid drawing cache key includes the new colours (SwRS PERF-07), so a theme change redraws.
- The HTML export shows the same colours.
- The writing skill gets copy-ready examples with no hard-coded colour: a heatmap (Vega-Lite), a
  treemap and a tree (Vega), a Sankey and a treemap (Mermaid, marked "beta"). It also gets the
  limit "Sankey Mermaid: no accents in names".
- Each example is checked in a light theme, a dark theme, the HTML export and Restricted Mode, by
  visual tests in the `diagrams` group.

What must not change:

- a colour the author writes in the chart or diagram source still wins;
- the Mermaid security level stays `strict`, and the page runs no inline script or style
  (the CSP is unchanged);
- the same theme and source still reuse the cached drawing, with no redraw (SwRS DIAG-005 S3,
  DIAG-009);
- approved StRS DIAG-001 and DIAG-006 are not touched.
