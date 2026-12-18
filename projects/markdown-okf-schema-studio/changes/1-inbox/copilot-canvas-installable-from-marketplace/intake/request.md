# Make the markdown-studio canvas usable after a marketplace install (no local build)

Owner's request, 2026-12-18 (written after PR #742 / issue #605).

Make the `markdown-studio` canvas of the GitHub Copilot App plugin directly usable after an install
from the GitHub marketplace, without a local build.

## Current problem (after PR #742 / issue #605)

- The plugin exposes the canvas at `com.github.copilot/extensions/markdown-studio/extension.json` and
  `extension.mjs`, so Copilot App finds it.
- Copilot App installs a marketplace plugin (`copilot plugin install markdown-okf-schema-studio@markdown-okf-schema-studio`
  or `gsemet/markdown-okf-schema-studio`) by copying the Git-tracked files without a build (`npm ci` / `esbuild`).
- `com.github.copilot/extensions/markdown-studio/build/` (about 32 MB: `host.cjs` about 1.9 MB and `assets/` about 29 MB
  with Mermaid, Draw.io, PlantUML, Excalidraw, KaTeX, Vega, worker) is in `.gitignore` on purpose, so any `open_canvas`
  on a plugin installed from GitHub fails with `studio_not_built`:
  "Build this plugin checkout first with `just dev` and `fnm exec -- npm run build:canvas`, then reload extensions."
- Today the only working way is a manual local build (`just dev && fnm exec -- npm run package:copilot && copilot plugin install ./out/reports/package/copilot-plugin`),
  while direct local installs are already marked deprecated by Copilot CLI.

## Goal

A user installs the plugin `markdown-okf-schema-studio` in GitHub Copilot App directly (marketplace / release)
and opens the `markdown-studio` canvas at once, without cloning or building the repository.

## Constraints and points to cover

1. Do not pollute the Git history of `main` with 32 MB of minified bundles at every commit: study and choose the distribution
   mechanism suited to Copilot CLI / Copilot App (for example, an automated publication in `.github/workflows/release.yml` of the content of
   `out/reports/package/copilot-plugin` to a dedicated orphan branch or tag, or a pre-packaged marketplace repository, or a GitHub Release artifact if
   `copilot plugin install` supports it).
2. Keep the exclusion from the VS Code VSIX (`com.github.copilot/**` stays out of the VS Code package and of the `test_plugin_manifests.py` checks).
3. Update the metadata and the documentation: the description in `plugin.json` and `.github/plugin/marketplace.json` names the canvas besides the two skills;
   update `README.md`, `docs/copilot-canvas.md`, and `skills/{review,writing-for-markdown-okf-schema-studio}/references/copilot-canvas.md` with the install path without build;
   update the requirements (`SwRS-MDOKFSTUDIO-DELIV-042` / `StRS-MDOKFSTUDIO-DELIV-005`) and check a real install of the plugin in Copilot App
   (that `plugin:markdown-okf-schema-studio:markdown-studio` opens without the local wrapper `.github/extensions/markdown-studio/`).
