# CR-595 before and after

Before: f74dea28aaec6a4f85013a4ff6b57237d1cb8562 (base of the PR). After: f959e14c8738a08fa6a7630bacd03a708fbb9826 (pushed head).

The change adds a page for a host that is not VS Code. At the base there is no standalone page, so there is nothing to
photograph "before": the sandboxed frame cannot be built (the head's tests do not even compile there, see verify.md,
claim 8). The "before" of the VS Code page is a byte comparison, not a picture (verify.md, claims 5 and 6).

| Pair | Before (f74dea28) | After (f959e14c) |
| --- | --- | --- |
| VS Code page HTML, 4 resolver cases and 3 status pages, nonce normalized | `html-base.json` | `html-head.json`: byte identical (`cmp`) |
| VSIX file list (`vsce ls`), 261 entries | `vsix-base.txt` | `vsix-head.txt`: identical, no `out/embed` entry although `out/embed/page` holds 23 files |
| Standalone page, light, dark, cream | no such page | `theme-light.png`, `theme-dark.png`, `theme-cream.png`, `theme-light-then-dark-no-reload.png` |
| Each engine in the sandboxed frame, light and dark | no such page | `mermaid-*`, `plantuml-*`, `vega-*`, `excalidraw-*`, `drawio-*` (`-light.png`, `-dark.png`) |

Reproduce, in a clean checkout with `npm ci` done:

    npm run compile && npm run bundle
    WT=<worktree> OUT=<dir> node --import ./scripts/register-myst-patches.mjs --test work/verifier/shoot.cjs
    WT=<worktree> DEST=<file> node --import ./scripts/register-myst-patches.mjs work/verifier/html-dump.cjs
    node_modules/.bin/vsce ls --no-dependencies | sort

The images show only the frame element, so no window title, user name or home path is in any of them (looked at all 14).
