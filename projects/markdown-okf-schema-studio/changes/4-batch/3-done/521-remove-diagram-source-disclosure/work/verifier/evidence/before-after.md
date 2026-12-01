# CR-521 before and after

Before: `d3fb82d9bc5336911bb4c6993b328188be59ba89` (origin/main, detached worktree). After:
`31251f74b6bdd5b491d7ed8a4f277ce123e5148c` (pushed head). Captured 2026-12-01.

All images come from the real preview page (real `renderPreviewDocument`, `buildPreviewWebviewHtml` and built page
bundles) in headless Chromium, and from the file the real `HtmlExportController` wrote, opened with JavaScript off. The
same Markdown on both sides. Each of the 8 images was opened: no username, no home folder.

| Pair | Before | After | What it shows |
| --- | --- | --- | --- |
| Preview, light | `before-preview-light.png` | `after-preview-light.png` | Before: "Diagram source" under the drawn and the failed Mermaid figure, no "Chart source" under either chart. After: nothing under a drawn figure; "Diagram source" under the failed diagram and "Chart source" under the failed chart, both closed. |
| HTML export from the dark theme | `before-export-dark.png` | `after-export-dark.png` | Before: a source section under each of the four figures. After: only under the two failed ones. The exported page is white with the dark pictures on both sides. |
| PlantUML preview, light | `before-plantuml-preview-light.png` | `after-plantuml-preview-light.png` | A drawn sequence diagram and `@startjson5` data that does not parse. Before: "Diagram source" under both. After: only under the failed one. |
| PlantUML HTML export, light | `before-plantuml-export-light.png` | `after-plantuml-export-light.png` | The same in the exported file. |

Not attached: the PlantUML export from the dark theme, where the engine's light-on-dark pictures are hard or impossible
to read on the white exported page, before and after alike.

Reproduce, each side from its own worktree after `just dev`, `fnm exec -- npm run compile` and
`fnm exec -- npm run bundle` (give `--import` a `file:///` URL for the base worktree's script):

```text
fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR folder>/work/verifier/realflow.cjs <worktree> <outdir> shots
fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR folder>/work/verifier/realflow.cjs <worktree> <outdir> plant
```
