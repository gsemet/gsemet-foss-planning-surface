## Summary

Mermaid diagrams in the preview were drawn too large: a two-state diagram filled the column height and a short flowchart took several screens. Node text also sat in the upper part of its box, edge labels carried an offset frame, and shadows were heavy. This change draws diagrams compact by default (14px text, tightened spacings) and cleans their look in every theme.

## Deliverables

```mermaid
flowchart LR
    A[mermaidFont: MERMAID_FONT_SIZE 14px] --> B[mermaidPreview: compact spacings per diagram type]
    B --> C[mermaidAuthorSize: author init wins per value]
    B --> D[mermaidCache: spacings in the drawing key]
    E[mermaidTheme: edge label, shadow, themeCSS] --> B
```

- Text is 14px (from 16px) and spacings are about 60 % of Mermaid's defaults, through the Mermaid configuration the page passes. No scale-to-fit and no height cap: a picture keeps its natural size.
- A size the author sets is respected: `:width:` only sets the shown width, and a font size or spacing in the diagram's own `%%{init}%%` or front matter wins per value.

## Changes

- `MERMAID_FONT_SIZE` is `14px`, the single source for the theme variable and the label measure element; the measure element no longer adds the browser's paragraph margin, so labels are measured as they are shown.
- One named constant of compact spacings, merged per diagram type with the sizing options.
- The spacings and the new theme colours enter the drawing key, so a diagram drawn with the old values is drawn again.
- The diagram style sheet gives edge labels the page background, and a lighter theme-coloured shadow, without `!important`.
- Requirements: DIAG-001, DIAG-005, DIAG-009 updated; tests and four visual scenarios (light, dark, cream, high contrast) added.

## Impacts

Screenshots before and after: added by the Verifier.

## Blast radius

Grade: 2

Every Mermaid diagram changes size and look; a plain `git revert` restores the previous drawing, and cached drawings are keyed so none is reused.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` (15 steps), visual scenarios v39 to v42
- [ ] Review
- [ ] CI green

## Known gaps

- Mermaid's default layout engine ignores node and rank spacing, so diagrams are drawn at 20px and shown at 0.7 (text reads at 14px). The scale also shrinks spacings, borders and shadows by 0.7. The two reference diagrams are about 25 to 45 % smaller (state 564x462 to 433x359, flow 501x916 to 346x688, Windows fonts).
- The off-centre node text could not be reproduced headless; the fix targets the measured paragraph margin.
