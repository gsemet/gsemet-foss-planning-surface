# Spec critic, round 2 (2026-12-01)

Read: critic-1.md, 02-answers.md (with the ruling on finding 1), the revised 03-change-spec.md;
CR-527 at 1d051819 and its r3 worktree (Excalidraw, uncommitted: `scripts/excalidraw-bundle.mjs`,
`test/page/excalidrawCsp.test.ts`, `excalidrawPreview.ts`); CR-529 at 3aa38348; origin/main 0e7bcf5f.

## Critic-1 findings

| # | Status | Where |
| --- | --- | --- |
| 1 Theme facts, check 8, filter inside the SVG | resolved (facts for `auto` / `simple` / `none`, check 8 with three fixtures, route B in the SVG, AC6 and AC9 accept either route); see B1 for the new gap | "Facts", check 8, "Theme", AC6, AC9 |
| 2 Bytes verbatim | resolved: `vendor/** -text -diff linguist-vendored`; AC0 on a fresh clone with `git check-attr text` = `unset` | "Bytes kept verbatim", AC0 |
| 3 CR-529 per tool | resolved: semgrep, detect-secrets, plugin-scanner, `.codexignore` (all four files exist at 3aa38348), order and AC16 | "Security scans" |
| 4 Rulings carried | resolved: header, owner decisions out of E-list, "Settled" table | header, E1-E5, "Settled" |
| 5 Build paths | resolved: `new URL("vendor/drawio/", import.meta.url)` is right (`esbuild.mjs` is at the root, the test runs it with `cwd` in a temp folder that links only `src/`); `LOADED_BUNDLES` entries match the existing `plantuml/LICENSE` form | "Build check", AC11 |
| 6 Tool exclusions | resolved | "Other tools" |
| 7 Models and identifiers | resolved: `excalidrawCsp.test.ts` + `chartCsp` timer control, `Graph.createOffscreenGraph`, `mxStencilRegistry` | step 0, bundle tests |
| 8 Page background | resolved as E4 | "Limits", E4 |

Paths checked and correct: `src/core/security/csp.ts`, `scripts/page-bundle.mjs`, `test/build/bundleSplit.test.ts`,
`test/security/builtPackage.test.ts`, `src/page/modules/plantumlBundle.markers.ts`,
`test/core/render/writingSkill.test.ts`, `test/shared/e2eGroups.ts`, `.vscodeignore` (adding `vendor/**`
is still needed: it is not listed today). Note: `excalidrawBundleOptions()` lives in the new
`scripts/excalidraw-bundle.mjs` in CR-527's r3 worktree, not in `scripts/page-bundle.mjs`; the Coder
puts the draw.io options next to it, wherever it lands (not blocking).

## Blocking

B1. **The light panel's colour has no source the page can read.** "Theme" (`none`) says the panel is
"the background of the light variant of the preview's theme, read from the theme's tokens". The page
holds only the current tokens (`--studio-*`, `src/core/preview/themeTokens.ts`, mapped from the host's
`--vscode-*` or set by the page's dark / white / cream mode). In a dark preview no light variant is
loaded, and with the VS Code mode on a dark host there is no light variant at all. The drawer gets
only `dark: boolean` (`diagramRuntime.ts`, from `isDarkBackground` of the body). As written, AC6 and
AC9 ("`none` keeps its colours on the light panel", "its light panel `rect`") cannot be met without
the Coder inventing the colour. Fix: name a fixed colour (for example `#ffffff`, draw.io's own page
colour, or the white mode's background constant), and state "the same padding as the figure" as a
number or as "the border `getSvg` adds" so check 8 and AC6 can measure it. A Chief of Staff ruling,
within the 2026-12-01 theme ruling's intent (the author's black lines on a light background).

## Minor (not blocking)

- AC6 "transparent outside the `none` panel" holds on the `theme-*` fixtures (no page background),
  so it does not clash with E4; say "on these fixtures" to keep it so.
