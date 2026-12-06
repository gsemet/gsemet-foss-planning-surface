<!-- Write the whole PR (title and body) in English, for a reader outside the project team:
no internal ids (CR, backlog, plan or task numbers). Put any such reference in an optional
last section "Internal references". -->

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

Drawn values, read from the real Chromium page, before (base) and after (this branch), dark theme
(page background `rgb(31, 31, 31)`):

| Diagram | Before | After |
| --- | --- | --- |
| Treemap section fill | `rgb(0, 0, 0)` at 0.6 opacity, luminance 0.004 (near-black) | `#4daafc` at 0.25 opacity, luminance 0.05 |
| Treemap leaf fill | `rgb(0, 0, 0)` at 0.3 opacity, luminance 0.008 | `#4daafc` at 0.2 opacity, luminance 0.04 |
| Sankey node fills | `#4e79a7 #f28e2c #e15759 #76b7b2 #59a14f` (Tableau10) | `#4daafc #f0a85c #6fcf97 #e57a93 #a78bda` (chart palette) |
| Sankey links | `mix-blend-mode: multiply` | `mix-blend-mode: normal` |

The four visual scenarios (light, dark, HTML export dark, Restricted Mode light) run in CI and their
screenshots are in the visual job's artifacts.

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
      `mermaidTheme`, `mermaidPreviewEntry`, `themeTokens`, `writingSkill`, and three Chromium cases in
      `chartCsp` (heatmap legend after the HTML export snapshot, Sankey image palette, treemap labels with an
      author colour kept). Four visual scenarios (`diagrams/v27`-`v30`): light, dark, HTML export dark and
      Restricted Mode light, each asserted from the drawn SVG (no near-black treemap rect, no Tableau10 colour
      in the Sankey, heatmap cells between `rampLow` and the accent, Vega tree links in the muted colour).
- [x] Requirements: SwRS DIAG-005 (S4, new S6 and S7), DIAG-009 S2, DIAG-123 S1 and DIAG-128 S1 updated;
      markers in code and tests; `just requirements-update` and `just requirements-lint` clean.
      Sources: `chartTheme.ts`, `mermaidTheme.ts`, `mermaidPreview.ts`, `vegaChart.ts`; tests: `chartCsp`,
      `chartTheme`, `mermaidTheme`, `vegaChart`, `mermaidPreviewEntry`.
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (ends with its CR and pull
      request references)
- [x] Local gates: `just check` (unit 5747 tests, 5739 pass, 8 skipped, 0 fail; requirements lint, boundaries, limits, exports, markers, security) and `check-no-merge-commits`, and `just preflight` (static stage on Windows, exit 0) at the pushed head; the four visual scenarios also captured locally on Windows
- [x] Review: inspector approved at 566ab5b95f0f499b758ee5876926776890e00c9e (the rebase onto the moved base); the earlier rounds were approved at 4ba47b91
- [x] CI green: `gh pr checks` at 566ab5b: checks, report, static, static-windows, viewer-graph, visual, visual-2 pass; the heavy run (`heavy=true`) at the same head is a success

## Known gaps

- Sankey: an author colour that equals one of the ten Tableau10 colours is repainted like a default
  colour; with more than 8 nodes the 10-to-8 colour fold repeats colours unevenly.
- The Sankey diagram's own style sheet still holds `.link { mix-blend-mode: multiply }`; the repaint
  overrides it on each link's inline style, so the drawn links are not multiplied.
- Under the page's content security policy, leaf treemap labels keep only their font size, so an
  author's label `color` on a leaf is not applied (already the case before this change).
- The Sphinx export has no Mermaid or Vega renderer (`grep -ri "mermaid\|vega" sphinx/` finds nothing),
  so there is nothing to align there.
- In dark themes the Vega tree's node labels stay dark grey on the dark page and are hard to read; the
  label colour of full Vega marks is not part of this change.
- The Linux visual baselines come from the CI visual jobs; the local Windows captures are not baselines.

## Internal references

- CR-536, batch-11; specification `03-change-spec.md`; investigation `work/investigator/investigation.md`;
  coder notes `work/coder/r1.md`.
