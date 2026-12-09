## Summary

Mermaid diagrams in the preview were drawn too large: a two-state diagram filled the column height and a short flowchart took several screens. Node text also sat in the upper part of its box, edge labels carried an offset frame, and shadows were heavy. This change draws diagrams smaller by default (drawn at 20px, shown at 0.7 so text reads at 14px) and cleans their look in every theme.

## Deliverables

```mermaid
flowchart LR
    A[mermaidFont: drawing size 20px, display scale 0.7] --> B[mermaidPreview: compact spacings, scaled img size]
    B --> C[mermaidAuthorSize: author init wins per value]
    B --> D[mermaidCache: spacings in the drawing key]
    E[mermaidTheme: edge label, shadow, themeCSS] --> B
```

- Diagrams are drawn at 20px and shown at 0.7, so text reads at 14px and the two reference diagrams are 22 to 31 % smaller on screen; spacings are about 60 % of Mermaid's defaults where the layout reads them. No scale-to-fit and no height cap.
- A size the author sets is respected: `:width:` is the only size (no scale), and a font size or spacing in the diagram's own `%%{init}%%` or front matter wins per value.

## Changes

- `MERMAID_FONT_SIZE` is `20px` with `MERMAID_DISPLAY_SCALE` 0.7, the single source for the theme variable and the label measure element; the measure element no longer adds the browser's paragraph margin, so labels are measured as they are shown.
- One named constant of compact spacings, merged per diagram type with the sizing options.
- The spacings and the new theme colours enter the drawing key, so a diagram drawn with the old values is drawn again.
- The diagram style sheet gives edge labels the page background, and a lighter theme-coloured shadow, without `!important`.
- Requirements: DIAG-001, DIAG-005, DIAG-009 updated; tests and four visual scenarios (light, dark, cream, high contrast) added.

## Impacts

Screenshots before and after: none attached; the four visual scenarios (light, dark, cream, high contrast) pass in CI (UNVERIFIED by screenshot).

## Blast radius

Grade: 2

Every Mermaid diagram changes size and look; a plain `git revert` restores the previous drawing, and cached drawings are keyed so none is reused.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (15 steps) passed at the pushed head; visual scenarios v39 to v42 passed
- [x] Review (approved at 7bb821b, committed as ba69af4)
- [x] CI green (gh pr checks 654 at ba69af4: static, static-windows, security, viewer-graph, visual 1-4 pass; heavy jobs run on dispatch, passed at 0b09e14)

## Known gaps

- Mermaid's default layout engine ignores node and rank spacing, so diagrams are drawn at 20px and shown at 0.7 (text reads at 14px). The scale also shrinks spacings, borders and shadows by 0.7. The two reference diagrams are 22 to 31 % smaller (state 564x462 to 433x359, flow 501x916 to 346x688, Windows fonts; the CI assertion runs on win32 only).
- The off-centre node text could not be reproduced headless; the fix targets the measured paragraph margin.
