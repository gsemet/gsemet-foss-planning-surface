<!-- Write the whole PR (title and body) in English, for a reader outside the project team:
no internal ids (CR, backlog, plan or task numbers). Put any such reference in an optional
last section "Internal references". -->

Title: feat(render): charts and diagrams take the theme's colours

## Summary

Vega heatmaps and Mermaid treemaps and Sankey diagrams ignore the editor theme: a Vega heatmap
uses Vega's own blue ramp, Vega tree links stay Vega blue, a Mermaid treemap is near-black in a
dark theme, and a Mermaid Sankey keeps its fixed Tableau10 colours with links that turn black in
a dark theme. This change gives all of them the one chart palette the Vega charts already use, so
a chart or diagram looks right in every theme.

## Deliverables

The Mermaid bundle and the Vega config now share one palette module; the Mermaid drawing is
repainted after the draw, before it becomes a `data:` image:

```mermaid
flowchart LR
  T[chartTheme.ts: palette, rampLow, labelColourOn] --> V[vegaChart.ts: heatmap and ramp ranges, muted path/shape/rule]
  T --> M[mermaidPreview.ts: cScale0-11, cScalePeer, cScaleLabel, themeCSS]
  M --> R[mermaidTheme.ts: Sankey and treemap repaint after the draw]
  R --> I[data: image, cache key holds palette and CSS]
```

Before/after screenshots (light, dark, HTML export, Restricted Mode) come from the visual CI run
and are attached when the scenarios land in this branch.

## Changes

- `chartTheme.ts` owns the chart palettes, `chartCategories`, the heatmap ramp low end
  (`rampLow`: background mixed with 10% of the accent), `contrastRatio` and `labelColourOn`
  (the label colour with the best contrast on a palette colour). `ChartTheme` gains `background`.
- `vegaChart.ts`: `range.heatmap` and `range.ramp` go from the near-background colour to the
  accent; full Vega `path`, `shape` and `rule` take the muted colour. A spec's own colours still win.
- `mermaidPreview.ts`: `cScale0-11`, `cScalePeer0-11` and `cScaleLabel0-11` come from the chart
  palette; the theme CSS lightens the treemap tints with plain rules (no `!important`); the cache
  key holds the palette and the CSS.
- New `mermaidTheme.ts`: after the draw, Sankey nodes and gradients are mapped from Tableau10 to
  the palette (author `nodeColors` are kept), Sankey links are no longer multiplied, and treemap
  default labels take the foreground (an author's `classDef` colour still wins).
- Side effect, accepted: mindmap, timeline, kanban and radar also read `cScale`, so they take the
  chart palette too.

## Impacts

Charts and diagrams follow the theme in light and dark. Mindmap, timeline, kanban and radar
sections change colour (palette colours with 4.5:1 label contrast). No setting is added.

## Blast radius

Grade: 2. The palette module and the Mermaid theme variables are shared by several diagram
types; a plain `git revert` restores the previous colours, but the visual baselines of the
diagrams group would need the matching update.

## Test plan

- [x] New or changed tests (they fail on the previous code): `vegaChart`, `chartTheme`,
      `mermaidTheme`, `mermaidPreviewEntry`, `themeTokens` (round 1)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: <!-- filled at ship -->
- [ ] Review
- [ ] CI green

## Known gaps

- Not yet in this branch: the Chromium tests of the HTML export, the writing-skill examples, the
  SwRS text and the visual scenarios (next round).
- Sankey: an author colour that equals one of the ten Tableau10 colours is repainted like a default
  colour; with more than 8 nodes the 10-to-8 colour fold repeats colours unevenly.

## Internal references

- CR-536, batch-11; specification `03-change-spec.md`; investigation `work/investigator/investigation.md`;
  coder notes `work/coder/r1.md`.
