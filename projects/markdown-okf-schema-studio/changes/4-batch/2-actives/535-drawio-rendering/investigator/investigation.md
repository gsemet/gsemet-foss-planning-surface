# CR-535 investigation: draw.io on the common diagram renderer

Read only. Worktree `batch-11-CR-535`, head `7140d14f` (= the CR-527 branch head). Spec read whole.
I did not read `.agents/constitution.md` or `pull-request.guidelines.md` (no development here); the
Coder must, and their evidence rules rank above section 6.

## 1. How CR-527's Excalidraw kind is wired (the pattern to copy)

| Layer | File | What it holds |
| --- | --- | --- |
| Descriptor | `src/core/render/diagramKinds.ts` | `SHIPPED_DIAGRAM_KINDS` has one entry: `id`, `label`, `fences`, `directives`, `extensions`, `plainImageSuffixes`, `sourceLanguage` (`json`), `options: []`, `script {bundle: "excalidrawPreview.js", attribute: "data-sphinx-preview-excalidraw", type: "classic"}`, `ownPageModule: false`. `MYSTMD_DIAGRAM_DIRECTIVES` is `[]`. |
| Figure / file / refusal / directive | `src/core/render/diagramFigures.ts`, `diagramFiles.ts`, `diagramRefusal.ts`, `diagramDirective.ts` | Generic, driven by the descriptor. A new kind needs no code here unless the `:page:` option needs it (see section 2, item 1). |
| Page runtime | `src/page/modules/diagramRuntime.ts` | One queue per kind. Cache key `JSON.stringify([kind.id, dark, options, source])`. It shows an `img` with a data: SVG. It sets `data-render-state` to rendered, error or unavailable. The error text is "Unable to render <label> diagram. Its source remains available below." A drawer's `options` come from `data-diagram-options`, so `options.page` reaches the drawer. |
| Script tag | `src/session/webviewScripts.ts` (`injectDiagramRenderers`) | One nonce `<script defer>` per bundle that `diagramScripts()` asks for. Driven by the descriptor, so no edit. |
| Drawer | `src/page/modules/excalidrawPreview.ts` | `(globalThis.studioDiagramDrawers ??= []).push({kind, draw(source, {dark, options})})`. |
| Page policy shim | `src/page/modules/excalidrawPlatform.ts` (`underPagePolicy`) | Makes FontFace and `setAttribute("style")` harmless under the CSP. draw.io's step 0 decides whether it needs one. |
| Bundle options | `scripts/excalidraw-bundle.mjs` (stub plugin), `scripts/page-bundle.mjs` (`excalidrawBundleOptions()`) | A single esbuild call. |
| Build | `esbuild.mjs` | `await build(excalidrawBundleOptions())`, then writes `out/bundle/excalidraw/LICENSE` from `scripts/excalidraw-licenses.txt` plus the React licences. Entry points are relative to the cwd. |
| Marker companion | `src/page/modules/excalidrawBundle.markers.ts` (also `plantumlBundle.markers.ts`) | Carries `@implements_req`. It exists because `requirements/config.yml` scope `diagrams` has `source_dirs` = `src`, `sphinx`, so `scripts/*.mjs` cannot hold markers. |

Test harness:
- `test/page/chartPage.ts`: `openPreviewPage(markdown, files, themeId, mode, runtime, options)` with `runtime: "vega" | "mermaid" | "plantuml" | "excalidraw"`. For `excalidraw` it writes `builtExcalidrawDrawer()` and supports `drawerScript: bundle | missing | empty | not-served`, `beforeLoad` and `pageRuntime`.
- `test/page/excalidrawCsp.test.ts` is the model for step 0.
  - It installs spies for Worker, WebAssembly, fetch and XHR.
  - It asserts the CSP has no unsafe-eval or unsafe-inline, and has `worker-src 'none'` and `connect-src 'none'`.
  - It checks `violationsOf`, the request log and `pixelsOf`.
  - Its control is `setTimeout("window.__evalRan = true", 0)` (line 121, no `nosemgrep`). `chartCsp.test.ts` line 65 has the same control.
- `test/build/bundleSplit.test.ts`: `MEASURED_EXCALIDRAW_BYTES = 1_653_346`, budget = measured x 1.1. It reads esbuild metafiles.
- `test/security/builtPackage.test.ts`: `LOADED_BUNDLES`, `assertExactExcalidraw`, an Excalidraw licence-notices check. It runs `esbuild.mjs` from a temp dir (cwd is not the repo) with `src` as a junction, and compares packaged `out/` with built `out/`.

## 2. Every place a new kind must be listed (draw.io)

Source and build:
1. `src/core/render/diagramKinds.ts`: add the draw.io descriptor (`id drawio`, `label draw.io`, fences `drawio`, directives `drawio`, extensions `.drawio`, plain-image suffixes `.drawio.svg`, `.drawio.png`, `sourceLanguage "xml"`, `options [{name: "page"}]`, bundle `drawioPreview.js`, attribute `data-sphinx-preview-drawio`). The `:page:` option parsing in `diagramDirective.ts` or `diagramFigures.ts` needs checking: the Excalidraw descriptor has `options: []`, so a kind with an option may be the first case and may need code there. I did not trace this.
2. `src/page/modules/drawioPreview.ts` (the drawer), a `drawioViewer.d.ts` if the viewer needs typing (tsconfig covers `src/**/*.ts`), and a `drawioBundle.markers.ts` companion.
3. `scripts/drawio-bundle.mjs` (new, shared helper). The bundle is a concatenation (prologue IIFE, viewer, stencils, drawer IIFE, each followed by a newline and `;`), not one esbuild call. So `esbuild.mjs` and the page tests must share one function. `check-unused-exports` counts `scripts/*.mjs` as consumers, so its exports must be used by `esbuild.mjs` or a test.
4. `esbuild.mjs`: build the bundle, resolve `vendor/drawio/` through `new URL(..., import.meta.url)` (cwd is a temp dir in the built-package test), check sha256 against `SOURCE.json`, write `out/bundle/drawio/LICENSE`.
5. `vendor/drawio/{viewer-static.min.js, stencils.min.js, LICENSE, SOURCE.json}`, never edited.
6. `justfile`: `update-drawio TAG` target (spec).
7. `.gitattributes`: append `vendor/** -text -diff linguist-vendored` at the END (the file starts with `* text=auto eol=lf`, and a later line wins).
8. `.vscodeignore`: add `vendor/**` (absent today).
9. `CONTRIBUTING.md`: a "Vendored code" paragraph.

Tests:
- New: `test/page/drawioCsp.test.ts` (step 0), `drawioPage.test.ts`, `test/core/render/drawioForms.test.ts`, `test/session/drawioScript.test.ts`, drawer unit tests, a click test (as in `excalidrawClick.test.ts`), fixtures (`drawioScenes.ts` or similar).
- Edit: `chartPage.ts` (`"drawio"` in the runtime union, `builtDrawioDrawer()`), `bundleSplit.test.ts` (draw.io budget = measured + 10 %, vendored files verbatim by sha256, `preview.js` has no `mxStencilRegistry`; the budget reads the concatenated text, not a metafile), `builtPackage.test.ts` (`LOADED_BUNDLES` gains `drawioPreview.js` and `drawio/LICENSE`, plus a draw.io licence check), `diagramFigures.test.ts`, `diagramFiles.test.ts`, `diagramKindFakes.ts`, `diagramFileClick.test.ts`, `diagramRuntime.test.ts`, `codeCopy.test.ts` (source panel has no copy button), `slashSyntaxCoverage.test.ts` (the fence list `["excalidraw","mermaid","plantuml","vega","vega-lite"]` gains `drawio`, with exceptions for "drawio fence" and "{drawio} file.drawio"), `writingSkill.test.ts` (FAMILIES, the `{figure|uml|plantuml|image|excalidraw}` regex, the stub-file function for `.excalidraw`).
- `test/shared/e2eGroups.ts`: the `diagrams` scope string. `test/site/e2eGroups.test.ts`: `SCENARIOS.length` is 533 and its failure message string. New scenarios change both.
- Visual: new `test/visual/drawioScenarios.ts` (model `excalidrawScenarios.ts`), `scenarioIds.ts`, `scenarioDefinitions1.ts`, `renderFixtures.ts` (lines 73-74 and 384-385 inject the script when the page has `myst-excalidraw-figure`; add the `data-sphinx-preview-drawio` analogue), `capture.py` and `capture_support.py` (`count_excalidraw_blocks` and the wait-for-rendered block need a draw.io analogue). The fixtures `100-excalidraw.md` and `101-excalidraw-broken.md` are inline only. A draw.io scenario needs `.drawio` files beside the fixture (subfolders `plantuml/` and `targets/` exist as precedent).

Docs, skill, glossary:
- `docs/user/drawio.md` (model `docs/user/excalidraw.md`) and `docs/user/README.md`; `CHANGELOG.md`.
- `skills/writing-for-markdown-okf-schema-studio/SKILL.md` (Diagrams and Images rows, Limits; at most 160 lines) and `references/examples.md`.
- `.agents/glossary/common.md`: entries "Diagram drawer", "Diagram file", "Diagram kind" exist. Add "vendored file" and "draw.io page".

Requirements:
- Next free numbers: StRS DIAG-018 and SwRS DIAG-138. On this branch the highest are StRS DIAG-017 and SwRS DIAG-137 (DIAG-016, 017 and 130..137 are proposed).
- SwRS DIAG-129's S1 table lists the Excalidraw row; draw.io adds a row.
- Also edit `requirements/tiers/{swrs,strs}/diagrams/index.md` and add a dated entry on top of `requirements/tiers/log.md` (CR-527's entry is 2026-12-01). Then run `just requirements-update`.
- Markers go in `src` and `test` only; `check-marker-companions.mjs` checks tracked files in the scope's source and test dirs.

Not needed (checked): `package.json` and the lock files (no dependency), `webviewScripts.ts`, `.dependency-cruiser.cjs` (CR-527's `.woff2` exception is for Excalidraw fonts), `.codexignore` (absent on this branch).

## 3. Gate tools that read the whole tree, and `vendor/drawio/`

Local gates (`just check`, `ci-static`, `preflight`):
- `check-file-sizes.mjs`: `git ls-files src test`, `.ts .mjs .js .py .css` only. It does not read `vendor/`.
- `check-boundaries.mjs`, `check-unused-exports.mjs`: `src`, `test`, `scripts`. Not `vendor/`.
- `check-marker-companions.mjs`: tracked files in the scope's source and test dirs. Not `vendor/`.
- `tsc`: `src/**/*.ts` and `test/**/*.ts`. Not `vendor/`.
- `test/build/test_plugin_manifests.py`: `ROOT.rglob("SKILL.md")`, which skips `node_modules` and `.venv`. A vendor folder without a SKILL.md is harmless.
- The `just --fmt` formatter covers the justfile only. I found no repo-wide linter or spell-check in the local gates, and no gate that enforces `.editorconfig`.
- `vsce package` honours `.vscodeignore`, so `vendor/**` must be added or the 9 MB of sources ship twice. `builtPackage.test.ts` would show the difference.
- Git: `* text=auto eol=lf` would rewrite line endings in the vendored files, so the sha256 would drift on Windows checkouts. The `-text` rule fixes this. Verify with `git check-attr text vendor/drawio/viewer-static.min.js` ("unset").

CR-529 security scans (these read every tracked file, so they WILL read `vendor/drawio/`):
- Not on this branch. None of `.semgrepignore`, `.secrets.baseline`, `.plugin-scanner-allowed.json`, `.codexignore`, `.semgrep/`, `just security-scan`, `just ci-security` exist here. They exist only on `chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` (read with `git cat-file -p`, no checkout).
- That branch's head is `e0c314d3` (local and `origin/`), not `3aa38348` as the spec says.
- semgrep:
  - CR-529's `.semgrepignore` holds comment lines only. It replaces semgrep's defaults, which would have skipped `vendor/` and `*.min.js`.
  - So `vendor/drawio/` needs a pattern line plus a comment saying why (the file's own rule).
  - Rules in `.semgrep/javascript.yml`: js-eval, js-new-function, js-string-timer, js-shell-command (ERROR), js-page-html-write (WARNING).
  - An exception is written `// nosemgrep: <rule-id> -- <reason>`.
- detect-secrets 1.5.0:
  - The scan runs `scan --all-files --no-verify --baseline .secrets.baseline` over a `git archive` export. The baseline has no `should_exclude_file` filter today.
  - The exclusion is `--exclude-files '^vendor/'`, recorded in the baseline's `filters_used`. I did not run it, so the exact effect must be checked by running.
  - New base64 test fixtures (for example a compressed diagram or a `data:image/png;base64` image) would also be flagged and need baseline entries or an obviously fake shape.
- plugin-scanner: `.plugin-scanner-allowed.json` holds `{file, rule, reason}` entries (all `DANGEROUS_DYNAMIC_EXECUTION` today). `scripts/security_scan_summary.py` fails on a high or critical finding that is not allowed AND on a stale entry. An entry for a vendored file must match exactly (file, rule). Exclude the folder if the tool allows it; otherwise list each finding.
- `.codexignore` lacks `vendor/`. Whether it should list it is for CR-529's owner.
- CR-529 also edited `esbuild.mjs` (`nosemgrep: js-new-function` on its `new Function` line) and `test/page/chartCsp.test.ts` line 65 (`nosemgrep: js-string-timer`). A draw.io CSP test that copies `excalidrawCsp.test.ts` line 121 or `chartCsp.test.ts` line 65 needs the same comment once CR-529 is merged below it. `excalidrawCsp.test.ts` line 121 already lacks it, so CR-527 and CR-529 must meet there.

## 4. The smallest change

1. Step 0 first (the spec's stop condition): a Chromium CSP page test of the vendored viewer, with the forbidden-features spies and the refused-timer control. If it cannot be green under `script-src 'nonce-...'` with no unsafe-eval, stop and report. Do not add a fallback.
2. Vendor the four files at tag `v32.7.10`, verified by sha256 against upstream and recorded in `SOURCE.json`.
3. Add the shared concatenation helper and wire `esbuild.mjs` through it.
4. Add the descriptor, the drawer and the marker companion. Add the `:page:` option handling and the theme route chosen by check 8 (A: `color-scheme` on the SVG root; B: filter inside the SVG). `adaptiveColors="none"` in a dark preview is drawn on a `#ffffff` panel `rect`.
5. Add tests, visual scenarios and fixtures.
6. Update the packaging and attribute files (`.vscodeignore`, `.gitattributes`).
7. Update docs, skill, glossary, requirements, changelog.

Nothing else: no change to the common runtime beyond what a second kind forces, and no dependency.

## 5. Risks

- **Size.** The bundle is about 9.3 MB (viewer 5,320,668 B, stencils 3,914,246 B, matching the upstream sizes I read with `gh api`). Excalidraw measured 1,653,346 B and PlantUML is 3.44 MB. The VSIX grows by that amount, and the page loads it only when a draw.io figure is on the page. `bundleSplit.test.ts` must prove `preview.js` has no `mxStencilRegistry`. Search the old budgets when adding the draw.io one: every `1_653_346` and every size budget that sums the bundles (`rg "1_653_346|MEASURED_"`) must be checked for derived values.
- **Annotated tag.** `v32.7.10` is an annotated tag. Tag object `96dbecbc...`, commit `7afea017...`. `SOURCE.json`'s `commit` must be the dereferenced commit `7afea0175e310a1d0ac2dad8ccc3b4ada0b01b38`, not the tag object.
- **Line endings.** The `.gitattributes` rule must come after `* text=auto`. `vendor/** -text -diff linguist-vendored`.
- **Cwd.** `builtPackage.test.ts` runs `esbuild.mjs` from a temp dir, so the vendor path must derive from `import.meta.url` while entry points stay cwd-relative. A path relative to the cwd would silently find no vendor folder or the wrong one.
- **Shared helper.** The test harness (`chartPage.ts`), `esbuild.mjs` and `bundleSplit.test.ts` must build the same bytes. Two copies of the concatenation would drift.
- **`;` guard.** Each part ends with a newline and `;`: a minified file without a trailing `;` would otherwise join with the next one.
- **Scan tools after CR-529.** See section 3. The order of landing matters. If CR-535 lands before CR-529, CR-529 must add the exclusions; if after, the Coder adds them in a rebase.
- **`SCENARIOS.length`.** `test/site/e2eGroups.test.ts` pins 533 and a long message string. Any new scenario breaks it until updated. It also conflicts with any other CR that adds scenarios.
- **Rebase conflicts.**
  - The branch `chantier/batch-11/cr-528-one-model-for-mermaid-plantuml-and-vega-` holds only the three CR-527 commits, rebased (`1d051819`, `08518b9c`, `d5c211ce`). It has no CR-528 work yet, so it gives no information on conflicts.
  - `chantier/batch-11/cr-536-charts-and-diagrams-take-the-theme-s-col` is NOT in this branch's ancestry (merge-base `35b1e0dd`). It edits `SKILL.md`, `SwRS-...-DIAG-128.md`, DIAG-005, 009, 123 and `requirements/tiers/log.md`, and its subject is chart and diagram colours following the editor theme. That overlaps this CR's theme route A or B and the log, skill and DIAG-128 edits. I only listed its file names; I did not read its diff.
  - Expected conflict areas with CR-528: `SHIPPED_DIAGRAM_KINDS`, the skill rows, DIAG-129 and 134..137, the e2eGroups scope string. CR-528 may also take SwRS numbers before this CR (DIAG-138 is a plan, not a reservation).
- **Skill length.** `SKILL.md` has a 160-line cap. The draw.io rows must fit, or the `writingSkill` test fails.
- **CSP.** The viewer was not run here. Whether it uses `eval`, `new Function`, inline styles, workers, `fetch` or WebAssembly is unknown until step 0 runs. The spec treats this as the stop condition.
- **Dark theme.** `adaptiveColors="none"` draws on a white panel. Check 8 decides between routes A and B. Route B (a filter inside the SVG) may change colour in the exported or copied SVG.
- **Vendored-code claims.** A "never edited" claim is proven only by the sha256 test. A test that only checks the file exists proves nothing.

## 6. Questions only the user can answer

1. The spec names CR-529's head as `3aa38348`; the branch is at `e0c314d3` (local and `origin/`). Is the spec's hash stale, or was a commit added since? I assumed stale; the exclusion plan is the same either way.
2. Does CR-529 land before CR-535? It decides who writes the scan exclusions (the Coder in a rebase, or CR-529 on a later pass) and whether the nosemgrep comment is needed in the new CSP test. The answer may already be in the batch order (`after: CR-527`); if so, say so and the Coder rebases onto CR-529 first.
3. Should the `.codexignore` of CR-529 list `vendor/`? It is CR-529's file; I would leave it to its owner.

No behaviour question is open: the spec's choices (tag, files, descriptor, theme routes, stop condition) are explicit.

## 7. Evidence plan

Kind of change: a new rendered feature (user-visible in the preview), plus a vendored third-party bundle, plus build, package and scan configuration.

What shows it before and after:
- **Step 0 (technical proof).** The output of the Chromium page test, run on fixtures `pages.drawio`, `compressed`, `labels`, `math`, `remote-image`, `hostile` and `theme-*`. It shows zero CSP violations, zero requests, zero workers, zero WebAssembly, the SVG checks, the bundle size, the `window` diff and the theme pixel check (route A or B). The round 1 report records the first green run. Include the refused-timer control result, so the test is shown able to fail.
- **User-visible before and after.** Visual scenarios in the `diagrams` group, cream and dark themes, captured with the project's visual harness (`test/visual/capture.py`). Before: a `drawio` fence or `.drawio` file shows as a plain code block or an unknown-file. After: the drawn diagram. The screenshots go in the PR body per `pull-request.guidelines.md`, which ranks above this plan. Check no image shows the username or the home folder (floor rule 8): the fixtures use relative paths.
- **Command outputs.**
  - `sha256sum vendor/drawio/*.js`, compared with `SOURCE.json` and with the upstream raw files at the dereferenced commit.
  - `git check-attr text vendor/drawio/viewer-static.min.js`, which must say "unset".
  - `just check` (includes unit, contract and security tests, `requirements-lint`, `check-unused-exports`, `check-boundaries`).
  - `just requirements-update`, then `just requirements-lint`.
  - `just preflight` (the static stage only on Windows).
  - After CR-529 is below this branch: `just security-scan` (or `just ci-security`).
  - Heavy CI: `gh workflow run ci.yml --ref <branch> -f heavy=true`, for the integration and acceptance jobs.
- **Measured figures in the PR body** (the release-notes rule "highlight performance" is for perf fixes; here it is a cost, so state it): bundle size, VSIX growth, and the time from script load to first drawing.

Technique: the project's own page tests in headless Chromium (`test/page/*`, with `chartPage.ts`), the visual capture, and `builtPackage.test.ts` for the package. Real VS Code scenarios (click, acceptance) run only in heavy CI.

What cannot be shown:
- The real VS Code window scenarios and the click-through of a `.drawio` file cannot be run in `just preflight` on Windows (it stops at the static stage). They are shown by heavy CI only.
- The scan exclusions cannot be exercised locally until CR-529's files exist on the branch the Coder builds on.
- The `just update-drawio TAG` target needs network and a real upstream tag. It can be run once, but its failure paths (bad sha, missing tag) are shown only by a test that fakes the download, if one is written.
- A passing page test does not show the viewer is free of dynamic code in paths no fixture reaches. The claim is limited to the fixtures listed.
