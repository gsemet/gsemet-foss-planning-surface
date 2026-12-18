# Switch the requirements site to okf-schema 0.20 chunks

Owner's go, given in the CoS chat on 2026-12-18: when okf-schema 0.20.0 is published
(PyPI and GitHub release), Studio moves to it, drops its own requirements viewer and
rebuilds as close as possible the same site from okf-schema's embeddable chunks.

Do not start before 0.20.0 is out. The okf-schema CoS tells us the moment it is published.

## What to do
- Raise the minimum okf-schema version to 0.20.0; move the scope list to `config.yml`.
- Wrap the chunks in Studio's site layout; set the cream look through the `--okfreq-*` overrides.
- Delete the custom model, pages, layout, map, viewer and styles that the report replaces.
- Keep the Mermaid step until CR-121 (SVG diagrams at generation time) is in 0.20.0, then use the delivered SVG (colours as `var(--okfreq-diagram-*)`) and drop Mermaid and its Chromium build.
- Compare 10 pages in light and dark against the current site before and after.

## Known inputs
- Trial findings and the 12 requests sent to okf-schema; their answers merged at main c208af3 (CR-119, CR-120); CR-121 in progress.
- Guide: `skills/okfreq/references/embedding.md` in the okf-schema repo; fixtures: 104 use-case diagrams.
- Studio side: `test/site/requirementsViewer/`, `test/site/siteTheme.ts`.
