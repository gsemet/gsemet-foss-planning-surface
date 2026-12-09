# CR-581 before and after

Before: `5e18bc1` (the base of that time; same tree as `b7efd4f`, where the image was rendered). After: `5dea2a7`, and again `6c926a7` (restack on CR-582).

| Pair | Shows |
|---|---|
| `pending-link-before-b7efd4fe.png`, `pending-link-after-5dea2a76.png` | Visual scenario `frontmatter-schema/v03-links-loading-dark-900`: the pending links look the same; 0 pixels differ. |
| `pending-link-before-b7efd4fe.png`, `pending-link-after-6c926a7.png` | The same scenario at the restacked head: 0 pixels differ. |
| `pending-link-crop-before-top-after-5dea2a76-bottom.png` | Rows 300 to 560 of the first pair, before on top, after below, a red bar between them. |

Earlier judgment, kept as the record of what round 4 fixed: `pending-link-after-cd73e25c.png` and `pending-link-crop-before-top-after-bottom.png` (`cd73e25`: the links took the link colour, 3845 pixels differ).

Reproduce, at each SHA (the base in a detached worktree):

1. `npm run visual:render`
2. `uv run --no-sync --group docs python test/visual/capture.py --scenario frontmatter-schema/v03-links-loading-dark-900`
3. Read `out/reports/e2e/screenshots/visual/frontmatter-schema/v03-links-loading-dark-900.png`.

In the base tree, `node esbuild.mjs` could not build the page bundles (no `node_modules` for the Excalidraw fonts), so the base render used the head's page bundles of that time; the two SHAs differ in no file under `src/page` or `esbuild.mjs`.
