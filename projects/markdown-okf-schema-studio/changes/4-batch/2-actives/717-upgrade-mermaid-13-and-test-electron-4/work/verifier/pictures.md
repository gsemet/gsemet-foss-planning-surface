# CR-717 C10: Mermaid before and after pictures

Before: origin/main ef8600c1 (Mermaid 12.4.1, CI run 52280583057). After: c35968c (Mermaid 13.0.0, CI run 52275059217).
Files are in `work/verifier/evidence/`; `<name>.png` is the side by side picture, before on the left.

`ci-*` pairs are screenshots of the CI visual artifacts. The artifacts have no class, ER, mindmap, gantt or pie scenario, so the
other pairs were rendered at both SHAs with the visual harness from the diagrams in `work/scratch/c10/types.md`.

The pictures predate the forced-colours fix being written: redo the high-contrast pairs at the final head.

## Regressions to look at first

1. Sequence, all themes: note text overflows its box (`sequence-light.png`).
2. Gantt, dark: 'Upgrade libraries' unreadable (`gantt-dark.png`).
3. High contrast: SVG text labels no longer follow forced colours (`class-high-contrast.png`).
4. ER, dark: optional-cardinality circle filled white (`er-dark.png`).
5. Mindmap, all themes: mismatched underline under each node (`mindmap-light.png`).

## Pairs

- `class-cream-before.png`, `class-cream-after.png`, `class-cream.png` (ef8600c1 to c35968c): inheritance triangle now touches its box, edge labels boxed, tighter; no cut text.
- `class-dark-before.png`, `class-dark-after.png`, `class-dark.png` (ef8600c1 to c35968c): inheritance triangle now touches its box, edge labels boxed, tighter; no cut text.
- `class-high-contrast-before.png`, `class-high-contrast-after.png`, `class-high-contrast.png` (ef8600c1 to c35968c): inheritance triangle now touches its box, edge labels boxed, tighter; no cut text; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `class-light-before.png`, `class-light-after.png`, `class-light.png` (ef8600c1 to c35968c): inheritance triangle now touches its box, edge labels boxed, tighter; no cut text.
- `er-cream-before.png`, `er-cream-after.png`, `er-cream.png` (ef8600c1 to c35968c): larger labels, edge labels boxed; no cut text.
- `er-dark-before.png`, `er-dark-after.png`, `er-dark.png` (ef8600c1 to c35968c): larger labels, edge labels boxed; no cut text; REGRESSION (to judge): the optional-cardinality circle is filled solid white (hollow before); better: the first attribute rows were blank light grey before and are readable now.
- `er-high-contrast-before.png`, `er-high-contrast-after.png`, `er-high-contrast.png` (ef8600c1 to c35968c): larger labels, edge labels boxed; no cut text; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `er-light-before.png`, `er-light-after.png`, `er-light.png` (ef8600c1 to c35968c): larger labels, edge labels boxed; no cut text.
- `flowchart-cream-before.png`, `flowchart-cream-after.png`, `flowchart-cream.png` (ef8600c1 to c35968c): smaller and more compact, edge labels in rounded bordered boxes, smaller arrowheads, tighter lines; no cut text.
- `flowchart-dark-before.png`, `flowchart-dark-after.png`, `flowchart-dark.png` (ef8600c1 to c35968c): smaller and more compact, edge labels in rounded bordered boxes, smaller arrowheads, tighter lines; no cut text.
- `flowchart-high-contrast-before.png`, `flowchart-high-contrast-after.png`, `flowchart-high-contrast.png` (ef8600c1 to c35968c): smaller and more compact, edge labels in rounded bordered boxes, smaller arrowheads, tighter lines; no cut text; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `flowchart-light-before.png`, `flowchart-light-after.png`, `flowchart-light.png` (ef8600c1 to c35968c): smaller and more compact, edge labels in rounded bordered boxes, smaller arrowheads, tighter lines; no cut text.
- `gantt-cream-before.png`, `gantt-cream-after.png`, `gantt-cream.png` (ef8600c1 to c35968c): much better: bars and date axis were squashed and overlapping before, full width and readable now.
- `gantt-dark-before.png`, `gantt-dark-after.png`, `gantt-dark.png` (ef8600c1 to c35968c): much better: bars and date axis were squashed and overlapping before, full width and readable now; REGRESSION: done-task label 'Upgrade libraries' is light on the light grey bar, unreadable; 'Review' is small black text on the red bar.
- `gantt-high-contrast-before.png`, `gantt-high-contrast-after.png`, `gantt-high-contrast.png` (ef8600c1 to c35968c): much better: bars and date axis were squashed and overlapping before, full width and readable now; title grey where it was black (forced colours).
- `gantt-light-before.png`, `gantt-light-after.png`, `gantt-light.png` (ef8600c1 to c35968c): much better: bars and date axis were squashed and overlapping before, full width and readable now.
- `mindmap-cream-before.png`, `mindmap-cream-after.png`, `mindmap-cream.png` (ef8600c1 to c35968c): layout changed from radial to compact left/right tree; REGRESSION (minor): each node has a thin underline in a mismatched colour (pink under green, blue under orange, teal under pink).
- `mindmap-dark-before.png`, `mindmap-dark-after.png`, `mindmap-dark.png` (ef8600c1 to c35968c): layout changed from radial to compact left/right tree; REGRESSION (minor): each node has a thin underline in a mismatched colour (pink under green, blue under orange, teal under pink).
- `mindmap-high-contrast-before.png`, `mindmap-high-contrast-after.png`, `mindmap-high-contrast.png` (ef8600c1 to c35968c): layout changed from radial to compact left/right tree; REGRESSION (minor): each node has a thin underline in a mismatched colour (pink under green, blue under orange, teal under pink); REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `mindmap-light-before.png`, `mindmap-light-after.png`, `mindmap-light.png` (ef8600c1 to c35968c): layout changed from radial to compact left/right tree; REGRESSION (minor): each node has a thin underline in a mismatched colour (pink under green, blue under orange, teal under pink).
- `pie-cream-before.png`, `pie-cream-after.png`, `pie-cream.png` (ef8600c1 to c35968c): identical.
- `pie-dark-before.png`, `pie-dark-after.png`, `pie-dark.png` (ef8600c1 to c35968c): identical; slices have very low contrast both before and after (not from this change).
- `pie-high-contrast-before.png`, `pie-high-contrast-after.png`, `pie-high-contrast.png` (ef8600c1 to c35968c): identical.
- `pie-light-before.png`, `pie-light-after.png`, `pie-light.png` (ef8600c1 to c35968c): identical.
- `sankey-cream-before.png`, `sankey-cream-after.png`, `sankey-cream.png` (ef8600c1 to c35968c): essentially identical, palette holds.
- `sankey-dark-before.png`, `sankey-dark-after.png`, `sankey-dark.png` (ef8600c1 to c35968c): essentially identical, palette holds.
- `sankey-high-contrast-before.png`, `sankey-high-contrast-after.png`, `sankey-high-contrast.png` (ef8600c1 to c35968c): essentially identical, palette holds; no label colour change visible.
- `sankey-light-before.png`, `sankey-light-after.png`, `sankey-light.png` (ef8600c1 to c35968c): essentially identical, palette holds.
- `sequence-cream-before.png`, `sequence-cream-after.png`, `sequence-cream.png` (ef8600c1 to c35968c): REGRESSION: the note text 'The reading position is kept' is wider than its yellow box and spills out on both sides; text drawn at 20px instead of 16px, '[every save]' wraps to two lines, bottom actor nearly touches the note.
- `sequence-dark-before.png`, `sequence-dark-after.png`, `sequence-dark.png` (ef8600c1 to c35968c): REGRESSION: the note text 'The reading position is kept' is wider than its yellow box and spills out on both sides; text drawn at 20px instead of 16px, '[every save]' wraps to two lines, bottom actor nearly touches the note; actor box shadow gone (minor).
- `sequence-high-contrast-before.png`, `sequence-high-contrast-after.png`, `sequence-high-contrast.png` (ef8600c1 to c35968c): REGRESSION: the note text 'The reading position is kept' is wider than its yellow box and spills out on both sides; text drawn at 20px instead of 16px, '[every save]' wraps to two lines, bottom actor nearly touches the note; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `sequence-light-before.png`, `sequence-light-after.png`, `sequence-light.png` (ef8600c1 to c35968c): REGRESSION: the note text 'The reading position is kept' is wider than its yellow box and spills out on both sides; text drawn at 20px instead of 16px, '[every save]' wraps to two lines, bottom actor nearly touches the note.
- `state-cream-before.png`, `state-cream-after.png`, `state-cream.png` (ef8600c1 to c35968c): end marker clearly ringed (better), dashed note line, edge labels boxed; no cut text.
- `state-dark-before.png`, `state-dark-after.png`, `state-dark.png` (ef8600c1 to c35968c): end marker clearly ringed (better), dashed note line, edge labels boxed; no cut text.
- `state-high-contrast-before.png`, `state-high-contrast-after.png`, `state-high-contrast.png` (ef8600c1 to c35968c): end marker clearly ringed (better), dashed note line, edge labels boxed; no cut text; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `state-light-before.png`, `state-light-after.png`, `state-light.png` (ef8600c1 to c35968c): end marker clearly ringed (better), dashed note line, edge labels boxed; no cut text.
- `treemap-cream-before.png`, `treemap-cream-after.png`, `treemap-cream.png` (ef8600c1 to c35968c): essentially identical, tints and text hold.
- `treemap-dark-before.png`, `treemap-dark-after.png`, `treemap-dark.png` (ef8600c1 to c35968c): essentially identical, tints and text hold.
- `treemap-high-contrast-before.png`, `treemap-high-contrast-after.png`, `treemap-high-contrast.png` (ef8600c1 to c35968c): essentially identical, tints and text hold; no label colour change visible.
- `treemap-light-before.png`, `treemap-light-after.png`, `treemap-light.png` (ef8600c1 to c35968c): essentially identical, tints and text hold.
- `ci-chart-theme-dark-before.png`, `ci-chart-theme-dark-after.png`, `ci-chart-theme-dark.png` (ef8600c1 to c35968c): Mermaid Sankey and treemap unchanged, only shifted by a few pixels; Vega charts unchanged.
- `ci-chart-theme-light-before.png`, `ci-chart-theme-light-after.png`, `ci-chart-theme-light.png` (ef8600c1 to c35968c): Mermaid Sankey and treemap unchanged, only shifted by a few pixels; Vega charts unchanged.
- `ci-chart-theme-restricted-light-before.png`, `ci-chart-theme-restricted-light-after.png`, `ci-chart-theme-restricted-light.png` (ef8600c1 to c35968c): Mermaid Sankey and treemap unchanged, only shifted by a few pixels; Vega charts unchanged.
- `ci-diagram-files-cream-before.png`, `ci-diagram-files-cream-after.png`, `ci-diagram-files-cream.png` (ef8600c1 to c35968c): Mermaid file diagram only slightly smaller; other pictures unchanged.
- `ci-diagram-files-dark-before.png`, `ci-diagram-files-dark-after.png`, `ci-diagram-files-dark.png` (ef8600c1 to c35968c): Mermaid file diagram only slightly smaller; other pictures unchanged.
- `ci-export-html-cream-before.png`, `ci-export-html-cream-after.png`, `ci-export-html-cream.png` (ef8600c1 to c35968c): exported page: Mermaid diagram only slightly smaller; no cut text.
- `ci-export-html-dark-before.png`, `ci-export-html-dark-after.png`, `ci-export-html-dark.png` (ef8600c1 to c35968c): exported page: Mermaid diagram only slightly smaller; no cut text.
- `ci-flowchart-map-dark-before.png`, `ci-flowchart-map-dark-after.png`, `ci-flowchart-map-dark.png` (ef8600c1 to c35968c): flowchart smaller and compact, edge labels boxed, line jumps and arrowheads redrawn; no cut text.
- `ci-flowchart-map-fallback-before.png`, `ci-flowchart-map-fallback-after.png`, `ci-flowchart-map-fallback.png` (ef8600c1 to c35968c): flowchart smaller and compact, edge labels boxed, line jumps and arrowheads redrawn; no cut text; page 2064 to 2000 high.
- `ci-flowchart-map-light-before.png`, `ci-flowchart-map-light-after.png`, `ci-flowchart-map-light.png` (ef8600c1 to c35968c): flowchart smaller and compact, edge labels boxed, line jumps and arrowheads redrawn; no cut text.
- `ci-flowchart-picked-dark-before.png`, `ci-flowchart-picked-dark-after.png`, `ci-flowchart-picked-dark.png` (ef8600c1 to c35968c): picked flowchart element: diagram redrawn compact with boxed labels; no missing element seen.
- `ci-flowchart-picked-light-before.png`, `ci-flowchart-picked-light-after.png`, `ci-flowchart-picked-light.png` (ef8600c1 to c35968c): picked flowchart element: diagram redrawn compact with boxed labels; no missing element seen.
- `ci-release-showcase-cream-before.png`, `ci-release-showcase-cream-after.png`, `ci-release-showcase-cream.png` (ef8600c1 to c35968c): flowchart smaller with boxed labels, no cut text.
- `ci-showcase-diagrams-cream-before.png`, `ci-showcase-diagrams-cream-after.png`, `ci-showcase-diagrams-cream.png` (ef8600c1 to c35968c): Mermaid flowchart smaller with boxed labels, no cut text (the sequence diagram under it is PlantUML).
- `ci-state-compact-cream-before.png`, `ci-state-compact-cream-after.png`, `ci-state-compact-cream.png` (ef8600c1 to c35968c): state diagram and flowcharts more compact (page shorter), edge labels boxed, 28px author size kept; no cut text.
- `ci-state-compact-dark-before.png`, `ci-state-compact-dark-after.png`, `ci-state-compact-dark.png` (ef8600c1 to c35968c): state diagram and flowcharts more compact (page shorter), edge labels boxed, 28px author size kept; no cut text.
- `ci-state-compact-high-contrast-before.png`, `ci-state-compact-high-contrast-after.png`, `ci-state-compact-high-contrast.png` (ef8600c1 to c35968c): state diagram and flowcharts more compact (page shorter), edge labels boxed, 28px author size kept; no cut text; REGRESSION: labels no longer follow forced colours (black before, grey or theme colour after).
- `ci-state-compact-light-before.png`, `ci-state-compact-light-after.png`, `ci-state-compact-light.png` (ef8600c1 to c35968c): state diagram and flowcharts more compact (page shorter), edge labels boxed, 28px author size kept; no cut text.
- `ci-unresolved-sequence-light-before.png`, `ci-unresolved-sequence-light-after.png`, `ci-unresolved-sequence-light.png` (ef8600c1 to c35968c): sequence text larger (16px to 20px) and fits its boxes.
