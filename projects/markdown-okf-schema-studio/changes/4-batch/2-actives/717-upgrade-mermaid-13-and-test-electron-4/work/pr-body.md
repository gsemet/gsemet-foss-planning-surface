## Summary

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

What a reader can see change:

- Labels are SVG text: `br`, `b`, `strong`, `i`, `em`, `u`, `sub`, `sup` and links still work; other HTML in labels (styled `span`, `code`, `small`, `img`) and `fa:` icon names show as written.
- A mindmap with no layout of its own is arranged differently.
- In forced colours (Windows high contrast), a diagram now mostly keeps the theme colours. Before, the browser repainted the labels but not the shapes. Checked with Chromium's emulation only, not with Windows itself.
- Two colour fixes: odd entity attribute rows are readable on dark themes, and a treemap leaf with its own class colour keeps its label colour.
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
- Forced colours are left as Mermaid 13 draws them: restoring the old repaint would bring back unreadable labels on dark themes.

## Known gaps

- With a dark preview and light forced colours, odd entity attribute rows are grey on grey.
- With a light preview and dark forced colours, edge labels show as black boxes.
- **UNVERIFIED:** before and after pictures of the diagrams, for acceptance before the merge.
- **UNVERIFIED:** the real VS Code test jobs with `@vscode/test-electron` 4.

## Human decisions

- ELK stays the default layout.
- The error box for a source over 50,000 characters, and `fa:` names shown as text, are accepted.
- The before and after pictures are accepted by the maintainer before the merge.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` and `just requirements-ids-check` pass at `c35968c`
- [x] Review: approved, committed as `c35968c`
- [ ] CI green

## Internal references

CR-717 upgrade-mermaid-13-and-test-electron-4

🤖 Generated with [Claude Code](https://claude.com/claude-code)
