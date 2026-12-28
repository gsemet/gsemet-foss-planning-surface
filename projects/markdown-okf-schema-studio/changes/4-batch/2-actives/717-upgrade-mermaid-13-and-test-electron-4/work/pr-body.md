## Summary

Studio moves to Mermaid 13 and its test runners to `@vscode/test-electron` 4. Mermaid 13 draws a different SVG (new element markup, SVG text labels, colours as CSS variables, plugins for ELK, hand-drawn look and math), so the preview's drawing, theme and flowchart comments are adapted to keep working. This replaces #812 and #810.

## Deliverables

| Behaviour | After the upgrade |
| --- | --- |
| Diagrams | Drawn in your theme at the compact size; ELK stays the default for the diagram types that used it |
| Comments on flowchart boxes, arrows, subgraphs | Still offered, and stored comments still show |
| `layout: elk`, `look: handDrawn`, `$$…$$` | Drawn by Mermaid plugins, loaded only when a diagram needs them |
| Flowcharts of 501 to 5,000 arrows | Now drawn (before: an error), with their element comments |
| Text over 50,000 characters | Studio's error box with Mermaid's message (before: a picture saying the limit was exceeded) |

```mermaid
flowchart LR
  P[mermaidPreview] --> S[mermaidSizing: ELK per type, sizes]
  P --> T[mermaidTheme: theme variables, repaint]
  P --> L[lazy plugins: layout-elk, hand-drawn, math]
  E[diagramElements: v13 markup] --> P
```

## Changes

- `package.json`: `mermaid` 13, `@vscode/test-electron` 4, and the `layout-elk`, `plugin-hand-drawn` and `plugin-math` packages.
- `src/page/modules/mermaidPreview.ts`, new `mermaidSizing.ts`: lazy plugin registration; ELK named per diagram type; no more `mermaidAPI`, `themeCSS` or measure element.
- `src/page/modules/mermaidTheme.ts`: theme variables and repaint instead of the style sheet.
- `src/page/modules/diagramElements.ts`: finds elements in the new markup; keeps font family and size in the measured copy.
- `scripts/check-use-case-diagrams.mjs`: file line from Mermaid's error.
- `.gitleaks.toml`: allowance for the Mermaid chunks in the VSIX (minified parser code).

## Impacts

- Labels are SVG text: `br`, `b`, `strong`, `i`, `em`, `u`, `sub`, `sup` and links still work; other HTML in labels (styled `span`, `code`, `small`, `img`) and `fa:` icon names show as written.
- In Windows high contrast (forced colours), a diagram keeps the theme colours.
- Package sizes: VSIX 14,572,436 to 15,142,752 bytes; embed package 10,115,526 to 10,606,953 bytes.

## Blast radius

Grade: 2 — every diagram goes through the new Mermaid; reverting the pull request restores the previous version, and stored comments keep their targets.

## Autonomous decisions

- The arrow limit for element comments follows Mermaid's new 5,000, so every drawn flowchart lists its elements.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, `just requirements-update`
- [ ] Changelog: one line under `## Unreleased`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-717 upgrade-mermaid-13-and-test-electron-4
