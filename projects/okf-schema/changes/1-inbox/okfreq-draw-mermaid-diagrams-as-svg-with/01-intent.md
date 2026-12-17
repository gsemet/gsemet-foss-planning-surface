# okfreq: draw Mermaid diagrams as SVG with themable colours

okfreq draws the requirements' Mermaid diagrams as SVG when it generates the report, so every site that shows the report, okf-schema's own and Markdown OKF Studio, gets the same drawing without drawing it again.

- All three kinds Studio's 104 real diagrams use are drawn: sequenceDiagram, stateDiagram-v2 and flowchart, with the syntax they use (participant as, alt/opt/note, state "..." as, [*], labelled and dotted links, [( and {{ shapes).
- The drawing reuses Studio's approach: Mermaid, theme `base`, in a headless browser.
- By default the drawing is black and white and fits any theme. Every colour in the SVG is a CSS custom property with its default (`var(--okfreq-ink, ...)` and the other `--okfreq-*` settings), so a host changes the look by setting variables only: Studio sets its cream, a dark site sets dark values.
- Each drawing carries a role and a text alternative for screen readers. The Mermaid source stays in the manifest.
- The single page, the site, the chunks and okf-schema's own published report show the drawings.

Acceptance: Studio draws none of its 104 diagrams itself and gets the same cream look as today by setting variables only.

Out of scope: an in-house drawing engine for Mermaid; changing Studio's code.
Needs: the manifest of `okfreq-embeddable-report` (merged); the neutral defaults and the guide of `okfreq-neutral-default-theme-and-a-guide`.
