# Answers

Short name: `chart-theme`

1. 2026-12-01, owner, in the d3.js study thread: the study concluded "no d3.js block". The owner
   approved the request text as is ("Magnifique."), then asked: "Envoie ça au CoS pour
   implementation cette nuit". It goes in batch-11 tonight.
2. Findings of the study, made with an HTML prototype on the extension's versions (Vega 6.4.0,
   Vega-Lite 6.5.0, Mermaid 12.2.0). The prototype is `evidence/charts-theme-proto.html`, with a
   light/dark toggle and a today/proposed config toggle. It is the visual reference.
   - A Vega-Lite heatmap uses Vega's default ramp: `chartConfig` sets only `range.category` and
     `range.ordinal` (`src/page/modules/vegaChart.ts`).
   - Vega `path`, `shape` and `rule` are not in `vegaMarkColours`. Tree links come out Vega's
     default blue (seen). `rule` defaults to black (inferred, not seen).
   - The Mermaid treemap-beta draws black blocks in dark mode, because its cScale palette comes
     from `primaryColor` (`src/page/modules/mermaidPreview.ts` 72–80). The fix: `cScale0–11` and
     `cScalePeer0–11` from the chart category palette, with a matching `cScaleLabel`.
   - Mermaid sankey-beta: its nodes use a hard-coded schemeTableau10. Repainting the `fill`
     attributes after the draw works and stays CSP-safe. Its links use
     `mix-blend-mode: multiply`, which turns them black in dark mode; a CSS rule fixes it. It
     refuses non-ASCII labels ("Aperçu"), even quoted, so the skill states the limit.
   - No d3-sankey kind is needed.
3. Notes for the specification, from the study:
   - The writing-skill update is required in the same PR (writing-skill-maintenance guideline).
   - The Mermaid change touches the theme key of `mermaidCache.ts` (PERF-07): cached drawings must
     be redrawn when the palette changes.
4. Chief of Staff (night autonomy, no further grill): the specification follows the request text
   and these findings. Points the owner did not decide are the Chief of Staff's, written in the
   spec as settled. The CR is independent of CR-527 and CR-528, but the spec names any shared
   file in `src/page/modules/` or the `diagrams` visual group.
