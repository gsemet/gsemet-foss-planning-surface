# Spec critic, round 1 (2026-12-01)

Read: intake, 02-answers.md (2026-12-01 entries), 03-change-spec.md; CR-527's spec, answers, branch
head 1d051819 and its r3 worktree (Excalidraw, uncommitted); CR-529's branch head 3aa38348; origin/main
0e7bcf5f (fetched). The upstream file `viewer-static.min.js` at v32.7.10 was downloaded to check the
theme facts (5,320,668 bytes, as the spec says; no CR byte).

The contract with CR-527 holds: the descriptor fields, `options: [{ name: "page" }]` (an empty value
warns, diagramFigures.ts readOptions), `data-diagram-options` sorted JSON in the cache key
(diagramRuntime.ts), the `studioDiagramDrawers` queue, the `script` loop (webviewScripts.ts) and the
error / `unavailable` texts all match what the spec relies on. Blocking: 1 to 4.

## Blocking

1. **Theme: the facts are wrong and step 0 does not choose the route.**
   - The spec says the default colours switch and "colours the author set explicitly stay as set".
     In the viewer, `Graph.defaultAdaptiveColors = "auto"` (a file without `adaptiveColors`), and
     `mxSvgCanvas2D.getLightDarkColor` passes `"simple" == this.adaptiveColors`: only `simple`
     limits the switch to the default colours. With `auto`, explicit colours get a computed dark
     variant too. With `adaptiveColors="none"` the graph sets `color-scheme: light` (`setAdaptiveColors`) and nothing
     switches: black strokes and text on the transparent background are unreadable in a dark
     preview. The "Theme" section, the docs and the skill must state the measured behaviour for
     `auto`, `simple` and `none`. A rule is needed for `none` in a dark preview: for example the
     invert filter, or the light drawing on a light background. Either is a decision for the Chief
     of Staff.
   - The 2026-12-01 ruling says the theme route is "the Coder's choice **from step 0**". Step 0's
     checks 1 to 7 hold no theme check, and the spec chooses later, when the AC6 pixel test fails.
     Add a check 8: draw a default-colour fixture with no `adaptiveColors`, one with `simple` and
     one with `none`, dark and light, in a data: SVG `img`, and compare the pixels. The result picks
     the route, which is written in the round 1 report and the PR.
   - The filter fallback must go inside the SVG (on its root or a wrapping `g`), as Excalidraw's
     `exportWithDarkMode` does, not as CSS on the `img`. Otherwise the HTML export (AC9) loses the
     dark look. AC6 and AC9 assert `color-scheme` on the root, so they must also accept the route
     that was chosen.

2. **Vendored bytes are not kept verbatim.** `.gitattributes` begins with `* text=auto eol=lf`. The
   spec adds only `vendor/** -diff linguist-vendored`, so git normalises line endings on commit. Any
   CR in an upstream file changes the committed bytes, and then the "byte for byte from the tag"
   promise, `SOURCE.json`'s sha256 and the build check disagree on some checkout. Write
   `vendor/** -text -diff linguist-vendored` (or `binary linguist-vendored`). AC0 runs `sha256sum`
   on a fresh clone and compares it with the upstream raw file.

3. **CR-529's exclusions are not specified per tool.** CR-529 (3aa38348) has no single "exclude
   vendor/" switch:
   - `.semgrepignore` replaces semgrep's defaults on purpose (its default skipped `vendor/` and
     `*.min.js`) and requires a comment line for each pattern added;
   - detect-secrets runs `scan --all-files --baseline .secrets.baseline`. `stencils.min.js` is
     mostly compressed base64, so `Base64HighEntropyString` (limit 4.5) would report hundreds of
     hits. The exclusion must be an `--exclude-files '^vendor/'` filter recorded in the baseline's
     `filters_used`, not one `is_secret: false` entry per hit;
   - plugin-scanner takes only `.plugin-scanner-allowed.json` entries `{file, rule, reason}`
     (exact file and rule, no folder). A finding with no match blocks, and an entry that matches
     nothing fails as stale (`security_scan_summary.py`). So the entries are the exact (file, rule)
     pairs the scan reports on the two files (at least `DANGEROUS_DYNAMIC_EXECUTION` for
     `mxUtils.eval`). The Driver may use a path exclusion instead if plugin-scanner has one;
   - `.codexignore` gains `vendor/`, so a Codex plugin install does not carry the 9 MB.
   Each entry carries the ruling's reason, "unedited third-party files checked by sha256". Name the
   order: CR-529 is ahead in batch-11, so this CR adds the entries on top of it, and `just
   security-scan` (or `just ci-security`) passing at the head joins AC16. If this CR lands first,
   CR-529 adds them. Remove open point 6.

4. **The 2026-12-01 rulings are not carried into the spec.** The header cites only "first page,
   `:page:`". "Open points" 1 to 7 are still worded as open, for example "the owner may prefer the
   smaller bundle without stencils" and "Taken: vendored (E1)". Yet `drawio-Q1` (stencils, about
   9.3 MB) and `drawio-Q2` (vendored, `SOURCE.json`, `just update-drawio TAG`) are owner decisions.
   The Chief of Staff ruled on step 0 as a stop, `.dio` out, the theme route, the CR-529 exclusion
   and the closing comment (CoS gets approval, the Driver posts nothing). Move E1 and E2 out of
   "Decisions taken without the owner" (they are the owner's Q1 and Q2). E4 is a Chief of Staff
   ruling. Replace "Open points" with "Settled" (each with its source) and keep only step 0's
   outcome as the stop condition. Otherwise the Driver may ask the owner again or list owner
   choices as autonomous ones.

## Required, small

5. **Build paths and the built-package test.** `test/security/builtPackage.test.ts` runs
   `esbuild.mjs` with `cwd` set to a temporary folder where only `src/` is linked. A read of
   `vendor/drawio/…` relative to the working directory fails there. Make `esbuild.mjs` resolve
   `vendor/` and its licence text from `import.meta.url`, as CR-527 does for
   `scripts/excalidraw-licenses.txt`, or have the test link `vendor/` too. Add `drawioPreview.js`
   and `drawio/LICENSE` to `LOADED_BUNDLES` (AC11).

## Minor

6. The hygiene list asks for an exclusion with a comment in the formatter, linter, knip,
   `check-limits` and the import-boundary check. None of them reads `vendor/`: `just format` is
   `just --fmt`, `check-file-sizes.mjs` lists only `src` and `test`, `tsconfig` includes only
   `src`/`test` `*.ts`, and `check-unused-exports` reads `.ts`/`.mjs`. Ask for an exclusion only where
   a tool reads `vendor/`, and have the PR say which tools do.
7. Use CR-527's `test/page/excalidrawCsp.test.ts` (built bundle, real CSP, spies) as the model for
   step 0 and AC5, rather than `chartCsp.test.ts`, and keep `chartCsp`'s refused-timer control.
   Name `Graph.createOffscreenGraph` (it exists in the file) as the first lever of drawing step 5.
   For "`preview.js` holds none of the viewer", test an identifier only the viewer has (for
   example `mxStencilRegistry`): the drawer's own code names `mxGraphModel`.
8. A transparent export drops a `background` colour that the author set on the page. Say so in
   "Limits", or keep it when it is set. This is the Coder's choice, written in the PR.
