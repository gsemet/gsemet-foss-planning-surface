# CR-737 before and after

Before: base `2308f56`. After: head `a847d01`. Light theme (the change is direction and margins only, so no dark pair).

| Pair | What it shows |
| --- | --- |
| `before-lists-900.png` / `after-lists-900.png` | One page with the lists of C1 to C4 at 900 px: Arabic and Hebrew bullets, number and boxes move to the right beside their text |
| `before-lists-460.png` / `after-lists-460.png` | The same page at 460 px; nothing scrolls sideways |
| `before-export-900.png` / `after-export-900.png` | The exported HTML file of that page, opened in Chromium |
| `before-blocks-900.png` / `after-blocks-900.png` | A right-to-left item with code, table, formula, note, raw block and quote; inline code and formulas in right-to-left text |
| `after-blocks-460.png` | The same at 460 px |
| `before-more-460.png` / `after-more-460.png` | C6, C7 and deeper nesting at 460 px |

Reproduce: build the root (`npm run compile`), then for each build

`STUDIO_PROBE_ROOT=<root> STUDIO_PROBE_OUT=<folder> STUDIO_PROBE_TAG=before|after node --import <root URL>/scripts/register-myst-patches.mjs --test ../probe.test.cjs`

and `node ../compare.cjs` on the two JSON files (`../probe-out/`). The before root was a detached worktree of `2308f56`, removed afterwards.
