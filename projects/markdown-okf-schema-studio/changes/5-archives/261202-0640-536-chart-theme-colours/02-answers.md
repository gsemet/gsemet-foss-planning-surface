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
5. Chief of Staff, 2026-12-01, rulings on critic 1 (`work/critic-1.md`):
   - B1, treemap: no `!important` anywhere. The opacities are plain stylesheet rules (they beat
     Mermaid's attribute; the author's inline style still wins). The label colour uses whichever
     of a plain rule or the post-draw pass leaves an author-written colour winning on Mermaid
     12.2.0; the writer checks which, in the installed source, and writes the choice. A new
     acceptance row proves an author `fill`/`color` on a treemap node still wins.
   - B2, labels on the palette: for each palette colour, the label is white or the foreground,
     whichever contrasts more; the spec lists the measured ratios, each at least 4.5:1. Radar
     joins mindmap, timeline and kanban in the list of diagrams reading `cScale`. The light-theme
     "today" look is stated as inferred unless the writer checks it.
   - B3, tests: `recolourSankey` takes the parser and serializer as parameters; the unit test
     passes a small stub. The real path stays covered by a Chromium export test. No DOM library.
   - Non-blocking points: all taken. `SKILL.md` gets no new line. The overlap table adds CR-535,
     the Diagrams row conflict (line 43), CR-527's DIAG-128 S1 rows and the CR-528
     `mermaidPreview.ts` conflict near line 135, and drops the glossary cell unless the spec adds
     a term. PERF-07 is named as a code tag. The palette test uses `cScale1`. Heatmap checks test
     the first and last legend stop with defined "between" and "near-black". The Restricted Mode
     reference is fixed. The reader wrapper keeps the system-keyword filter. DIAG-005 S4 gets the
     fallback colours. The no-colour test covers only the new examples. The repaint runs after
     the `<br>` fix-up. The two Sankey edges (an author colour equal to a Tableau10 colour; more
     than 8 nodes) go to Known issues.
6. Chief of Staff, 2026-12-01, rulings on critic 2 (`work/critic-2.md`):
   - Blocking, `recolourTreemapLabels`: take the critic's fix. In the four label classes, rewrite
     every `fill` without `!important`, in any form (hex, `rgb()`), and keep every `!important`
     one: that is the author's. The unit cases and the Chromium `treemapValue` check from the
     review are added.
   - The browser defaults create `DOMParser` and `XMLSerializer` only when called; the test stub
     stays limited to the few named calls the passes use.
   - The background fallback (`#ffffff` / `#1e1e1e`) is defined in Change 1. One foreground
     fallback is used everywhere; the contrast table and Settled 7 use that same value.
