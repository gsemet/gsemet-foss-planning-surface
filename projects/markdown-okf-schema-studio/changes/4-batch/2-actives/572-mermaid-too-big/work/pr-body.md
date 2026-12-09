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

Before (main) and after (this branch) of the two reference diagrams, light and dark theme, same 900 px preview pane. The state diagram is 23 % shorter (901 to 696 px) and the flow diagram 25 % shorter (1809 to 1365 px); node text is centred in its box and edge labels have no offset frame.

State diagram, light:

| Before | After |
| --- | --- |
| ![state diagram before, light](https://github.com/user-attachments/assets/78fe96eb-d287-4263-bc19-07b65ba54189) | ![state diagram after, light](https://github.com/user-attachments/assets/4eb233a6-76f5-4b93-9fc7-81a7684e36d0) |

State diagram, dark:

| Before | After |
| --- | --- |
| ![state diagram before, dark](https://github.com/user-attachments/assets/ef64ea7e-fddf-403e-8fbe-d83b0dcf05f2) | ![state diagram after, dark](https://github.com/user-attachments/assets/ea23f784-b26d-4e18-aed0-6bf645ea73a5) |

Flow diagram, light:

| Before | After |
| --- | --- |
| ![flow diagram before, light](https://github.com/user-attachments/assets/98d51af5-d6be-48fe-9fad-3e523fdb059a) | ![flow diagram after, light](https://github.com/user-attachments/assets/d43bf95f-b3dc-405d-8da0-3b4dfa746fd7) |

Flow diagram, dark:

| Before | After |
| --- | --- |
| ![flow diagram before, dark](https://github.com/user-attachments/assets/84a2ce76-6faf-45b7-95a4-cca8cabc6d28) | ![flow diagram after, dark](https://github.com/user-attachments/assets/e1266704-8744-46bd-b60f-45fefd867bde) |

The four visual scenarios (light, dark, cream, high contrast) also pass in CI.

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
