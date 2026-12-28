## Summary

*This description covers commit `c49acdb`.*

Studio moves to Mermaid 13 and its real-window test runners to `@vscode/test-electron` 4. Mermaid 13 draws a different SVG (new element markup, labels as SVG text, colours as CSS variables, separate plugins for ELK, hand-drawn look and math), so the preview's drawing, theme and flowchart comments are adapted to keep working. This pull request replaces #812 and #810.

## Deliverables

| Behaviour | After the upgrade |
| --- | --- |
| Diagrams | Drawn in your theme at the compact size; ELK stays the default for the diagram types that used it |
| Comments on flowchart boxes, arrows, subgraphs | Still offered up to 500 arrows, and stored comments still show |
| `layout: elk`, `look: handDrawn`, `$$…$$` | Drawn by Mermaid plugins, loaded only when a diagram needs them |
| Flowcharts of 501 to 5,000 arrows | Now drawn (before: an error); commented as a whole |
| Source over 50,000 characters | Studio's error box with Mermaid's message (before: a picture saying the limit was exceeded) |

```mermaid
flowchart LR
  P[mermaidPreview] --> S[mermaidSizing: layout per type, sizes]
  P --> T[mermaidTheme: theme variables, repaint]
  P --> L[lazy plugins: ELK, hand drawn, math]
  E[diagramElements: new markup] --> P
```

## Changes

- `package.json`: `mermaid` 13, `@vscode/test-electron` 4, and the `layout-elk`, `plugin-hand-drawn` and `plugin-math` packages of Mermaid.
- `src/page/modules/mermaidPreview.ts` and the new `mermaidSizing.ts`: plugins registered before the first drawing and loaded on demand; the layout named per diagram type (a swimlane keeps its lanes); no more `mermaidAPI`, `themeCSS` or measuring element.
- `src/page/modules/mermaidTheme.ts`: theme variables and a repaint step instead of the style sheet.
- `src/page/modules/diagramElements.ts`: finds boxes, arrows, labels and subgraphs in the new markup, and measures them in the right font.
- `scripts/check-use-case-diagrams.mjs`: the file line of a broken diagram comes from Mermaid's error.
- `.gitleaks.toml`: an allowance for the Mermaid chunks in the VSIX (minified parser code).

## Impacts

Before and after pictures, side by side (before on the left: Mermaid 12.4.1; after on the right: the upgrade, captured before the branch was rebased onto the stack, with the same drawing code; high contrast is Chromium's emulation):

<details><summary>Sequence</summary>

![sequence-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sequence-light-final.png)

![sequence-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sequence-dark-final.png)

![sequence-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sequence-cream-final.png)

![sequence-high-contrast](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sequence-high-contrast-final.png)

</details>
<details><summary>Gantt</summary>

![gantt-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/gantt-light-final.png)

![gantt-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/gantt-dark-final.png)

</details>
<details><summary>Mindmap</summary>

![mindmap-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/mindmap-light-final.png)

![mindmap-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/mindmap-dark-final.png)

![mindmap-high-contrast](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/mindmap-high-contrast-final.png)

</details>
<details><summary>Entity relationship</summary>

![er-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/er-light-final.png)

![er-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/er-dark-final.png)

</details>
<details><summary>Flowchart</summary>

![flowchart-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/flowchart-light-final.png)

![flowchart-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/flowchart-dark-final.png)

![flowchart-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/flowchart-cream-final.png)

</details>
<details><summary>Class, state, treemap, Sankey, pie</summary>

![class-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/class-light-final.png)

![class-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/class-dark-final.png)

![state-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/state-light-final.png)

![state-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/state-dark-final.png)

![treemap-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/treemap-light-final.png)

![treemap-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/treemap-dark-final.png)

![sankey-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sankey-light-final.png)

![sankey-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/sankey-dark-final.png)

![pie-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/pie-light-final.png)

![pie-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/95455a1da4ce014ece3ff4f0999c3f2176685b05/pie-dark-final.png)

</details>
<details><summary>The 19 visual scenarios</summary>

Before captured on Linux, after on Windows, so fonts and page text differ. The high-contrast before picture had lost forced colours, a fault of the old capture.

![chart-theme-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-chart-theme-dark.png)

![chart-theme-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-chart-theme-light.png)

![chart-theme-restricted-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-chart-theme-restricted-light.png)

![diagram-files-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-diagram-files-cream.png)

![diagram-files-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-diagram-files-dark.png)

![export-html-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-export-html-cream.png)

![export-html-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-export-html-dark.png)

![flowchart-map-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-flowchart-map-dark.png)

![flowchart-map-fallback](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-flowchart-map-fallback.png)

![flowchart-map-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-flowchart-map-light.png)

![flowchart-picked-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-flowchart-picked-dark.png)

![flowchart-picked-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-flowchart-picked-light.png)

![release-showcase-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-release-showcase-cream.png)

![showcase-diagrams-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-showcase-diagrams-cream.png)

![state-compact-cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-state-compact-cream.png)

![state-compact-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-state-compact-dark.png)

![state-compact-high-contrast](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-state-compact-high-contrast.png)

![state-compact-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-state-compact-light.png)

![unresolved-sequence-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/1d5a15334deff6d5edb14c2e6711415558d644fb/scenario-unresolved-sequence-light.png)

</details>

What a reader can see change:

- Labels are SVG text: `br`, `b`, `strong`, `i`, `em`, `u`, `sub`, `sup` and links still work; other HTML in labels (styled `span`, `code`, `small`, `img`) and `fa:` icon names show as written.
- A mindmap with no layout of its own is arranged differently, as a tree on both sides of its root.
- Gantt chart text is about 10 % smaller, because the chart is drawn wider and scaled to fit; the date axis no longer overlaps itself.
- A sequence loop title can now take two lines.
- In forced colours (Windows high contrast), a diagram looks as it does without forced colours, on the preview's background. Before, the browser repainted the labels but not the shapes. Checked with Chromium's emulation only, not with Windows itself.
- Fixes on top of the upgrade: sequence text keeps its former size and notes hold it at every alignment; dark Gantt labels, entity rows and markers, and treemap class colours are readable; mindmap nodes have no stray underlines.
- Package sizes: the VSIX goes from 14.6 MB to about 15.1 MB and the embed package from 10.1 MB to about 10.6 MB.

Changed test assertions, and why:

- Element tests read `data-id` markup and take an arrow's line as the path that is not an arrowhead: the new SVG.
- Label measurements read SVG text (one `tspan` per line) instead of HTML labels, and now assert how many labels they found.
- The tests of the measuring element and the Mermaid style sheet are replaced by tests of the theme variables and the repaint: both are gone.
- The content security test now allows no violation at all: measuring no longer writes styles.
- A source over 50,000 characters is expected to show the error box, and the broken-diagram tests expect Mermaid 13's message.

## Blast radius

Grade: 2 — every diagram goes through the new Mermaid; reverting the pull request restores the previous version, and stored comments keep their targets.

## Autonomous decisions

- The 500-arrow limit of element comments stays, although Mermaid now draws up to 5,000 arrows: reading the elements of a very large drawing could freeze the preview.
- The mindmap arrangement changes: Mermaid 13 no longer has the previous engine.
- In forced colours the diagram keeps the preview theme's colours: restoring the old label repaint would bring back unreadable labels on dark themes.

## Known gaps

- A widened sequence note can stick out of the sides of its loop frame; its text stays readable.
- **UNVERIFIED:** the heavy CI jobs (integration, acceptance, perf, stress) at `c49acdb`.
- The pictures were captured before the rebase onto the stack; the drawing code is the same.

## Human decisions

- ELK stays the default layout.
- The error box for a source over 50,000 characters, and `fa:` names shown as text, are accepted.
- The before and after pictures are accepted by the maintainer before the merge.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] CI static, unit, security, visual and equality jobs at `c49acdb` (they cover the local check and security scan)
- [x] Review: approved at `c49acdb`
- [x] Verified at `c49acdb`
- [x] CI green

## Internal references

CR-717 upgrade-mermaid-13-and-test-electron-4

🤖 Generated with [Claude Code](https://claude.com/claude-code)

