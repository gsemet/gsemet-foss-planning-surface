# CR-581 before and after

Before: `b7efd4fed1b8` (CR-579's head, the base this branch carries). After: `cd73e25c2911deeca68c3f1fd0cfbed338fc219f`.

| Pair | Shows |
|---|---|
| `pending-link-before-b7efd4fe.png`, `pending-link-after-cd73e25c.png` | Visual scenario `frontmatter-schema/v03-links-loading-dark-900`: the pending links turn from the text colour to the link colour (text, underline and spinner). Pixels differ only in the box (422,390)-(630,468). |
| `pending-link-crop-before-top-after-bottom.png` | Rows 300 to 600 of both, before on top, after below, a red bar between them. |

Computed colour of the pending link in the exported pages: before `rgb(204, 204, 204)` (a `span`, the cell's colour), after `rgb(77, 170, 252)` (an `a`, the theme's `textLink-foreground`).

Reproduce, at each SHA (the base in a detached worktree):

1. `npm run visual:render`
2. `uv run --no-sync --group docs python test/visual/capture.py --scenario frontmatter-schema/v03-links-loading-dark-900`
3. Read `out/reports/e2e/screenshots/visual/frontmatter-schema/v03-links-loading-dark-900.png`.

In my base tree under `out/`, `node esbuild.mjs` could not build the page bundles (it found no `node_modules` for the Excalidraw fonts), so the base render used the head's page bundles; `git diff b7efd4fe cd73e25c` names no file under `src/page`, `src/core/preview/styles` or `esbuild.mjs`.
