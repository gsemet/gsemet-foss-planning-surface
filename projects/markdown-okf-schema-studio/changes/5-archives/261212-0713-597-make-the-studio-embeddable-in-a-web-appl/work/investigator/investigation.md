# Investigation CR-597 (embeddable Studio 4/4)

Worktree read at c9d7510a (head of CR-596). Nothing was run or built; this is a read of the code.

## Gaps between the spec and the code (to settle first)

1. `src/host-web/createStudio.ts` does not exist. CR-596 left `src/host-web/index.ts`, already the
   thin entry: it exports `createStudio`, type-only exports, a dynamic `import("./webStudio.js")`
   and a dynamic `import("@studio/embed-page-assets")` (alias set by `scripts/web-host-bundle.mjs`,
   declared in `src/host-web/embedAssets.d.ts`). So `packageEntry.ts` would wrap a wrapper.
   Smallest: use `index.ts` as the package entry and create no `packageEntry.ts`. The SwRS
   `@implements_req` then go to `index.ts` and `scripts/embed-package.mjs`. Needs the Foreman's
   ruling (spec text names `packageEntry.ts` three times).
2. `src/host-web/types.ts` imports `StudioMode` from `../core/protocol/studioMode` (and re-exports
   it). The spec wants one `index.d.ts` that imports no other file: `tsc --declaration` would emit
   two. The build must inline: emit with tsc (or the TS API) and replace the `StudioMode` import by
   its one-line type (`"readwrite" | "limited" | "readonly"`), then fail if any `import ... from`
   remains.
3. `scripts/web-host-bundle.mjs` already exports `webHostBundleOptions({cwd, minify})` and
   `buildWebHost` (written "so the package step builds from the same entry"). Reuse them: it
   builds `out/embed/host/` (index.js + chunks, splitting, ESM, browser options). Needs
   `npm run bundle` first (writes `out/embed/page/*`). So `embed-package.mjs` = run
   `buildWebHost({minify:true})`, copy `out/embed/host/` and `out/embed/page/` (js only) into
   `out/embed/package/`, check that the host's alias import of the page index resolves to a
   relative specifier (esbuild externalises nothing here: it BUNDLES `out/embed/page/index.js`;
   each asset is a dynamic import so it becomes a chunk; verify chunk names/one chunk per engine,
   no duplicate module).
4. Page assets already exist as `out/embed/page/<name>.js` (+ `.packages.json`, licences under
   `katex|plantuml|excalidraw|drawio/LICENSE`): runtime, styles, katex, mermaid, plantuml, vega,
   excalidraw, drawio, render-worker. The `.packages.json` lists feed THIRD-PARTY-NOTICES. The
   `.packages.json` and LICENSE files must NOT be copied into the package (allowed non-JS list is
   `package.json`, `LICENSE`, `THIRD-PARTY-NOTICES.md`, `index.d.ts`).
5. Bundling the host with esbuild splits the asset index modules: if the host is already bundled
   from `index.ts`, the package has no separate "thin entry then host chunk" unless splitting keeps
   `webStudio` as its own chunk (it does: dynamic import). Check in the first build that
   `index.js` is small and imports `webStudio-*.js` and assets only dynamically.

## Files and entry points

New:
- `scripts/embed-package.mjs`, npm `package:embed` (`npm run compile && npm run bundle && node
  scripts/embed-package.mjs`, like `package`), justfile `package-embed`, `embed-api-check`.
  Build checks (import.meta.url, file allowlist, eval/new Function in chunks built from src/ only:
  tell them apart by the metafile inputs, not by name), licences via metafile packages
  (`bundledPackages` in `scripts/embed-page-assets.mjs` is not exported: export it or copy the
  regex; read `*.packages.json` for the engines), `npm pack` to `out/reports/package/`.
- `docs/embed/api.d.ts`, `docs/embed/README.md`; `examples/embed-vite/**` (package.json, lock,
  index.html, src/, fixtures/, serve.mjs); `test/embed/**` (14 scenarios, playwright-core is
  already a root devDependency; Chromium path: see `test/host-web/harness.ts` and
  `STUDIO_REQUIRE_CHROMIUM`); `just ci-embed`, npm `test:embed`.
Changed:
- `scripts/release_notes.py` `check()` (line 73): add the API-snapshot rule (`git tag`, `git show
  v<prev>:docs/embed/api.d.ts`; "previous version tag" = latest tag below the current version);
  tests in `test/build/test_release.py`.
- `.github/workflows/release.yml` (job `package`, after `npm run package` line 101; attach step line
  104-111), `test/build/test_workflows.py` (add the embed tests; update the line-300 preflight skip
  message assertion and the `needs` of `checks`, line 965 of ci.yml).
- `.github/workflows/ci.yml` new job `embed` modelled on `viewer-graph` (line 425), added to
  `needs` of `checks` (965); `justfile` (`dev`, `dev-ci`, `update`, `audit`, `preflight` after
  `ci-viewer-graph`, skip message line 826); `.github/dependabot.yml`; `.vscodeignore`
  (`docs/embed/**`, `examples/**`); `scripts/check-marker-companions.mjs:70`
  `ACCEPTANCE_OUTSIDE_DIRS` + `"test/embed"` (test in `test/build/checkMarkers.test.ts`);
  `scripts/gitleaks_scan.py` + `just security-scan` (also unpack the `.tgz`); `package.json`
  (`test:unit` glob does not include `test/embed`: keep it out, those run in `ci-embed`);
  `scripts/package-content-allowlist.txt` (CoS O-42: the VSIX must not change, so probably no entry,
  but the `.vscodeignore` globs must keep `examples/**`, `docs/embed/**` out; check the allowlist
  check passes); docs: `AGENTS.md`, `CONTRIBUTING.md` (How to Release), `ci.guidelines.md` rule 13,
  `release-process.guidelines.md`, `docs/how-we-test.md` (`test/site/howWeTest.test.ts`), `README.md`,
  `CHANGELOG.md`, requirements (new SwRS via `okfreq new`, `requirements/tiers/log.md`).

## Risks

- `tsconfig.json` includes `test/**/*.ts`: `test/embed` compiles in `npm run compile`; the scenarios
  need `playwright-core` types only. `examples/` is outside `src|test`, so out of tsc, boundaries
  (check `.dependency-cruiser.cjs` and `check-unused-exports`, `check-file-sizes` scopes), but it
  holds `.tsx`/`.jsx` that Prettier/format (`just check` formats first) and secret/semgrep scans
  will see; add ignores if needed. Do not use TypeScript in the sample (no vite config, default
  esbuild handles it, but root tsc would not see it anyway).
- Several lock files: `just dev-ci` stage `security` must not install the sample; `package-lock` of
  the sample must not contain the package under test.
- Scenarios 4-11 depend on part 3's behaviour (`test/host-web/*InChromium`). Gaps go back to CR-596's
  branch per the spec. Real risk: the 14 scenarios plus the sample are large; time budget of the job
  (15 min) is a guess.
- CSP proof: the iframe is sandboxed and uses `blob:` worker and `srcdoc`; `worker-src 'self' blob:`
  only. Scenario 3 may expose that engines inside the frame (srcdoc inherits the embedder CSP) need
  `unsafe-eval` or `blob:` in `script-src`; if so, that is a part 2/3 fix, not here.
- Spec sections that quote values to search: the preflight skip message exists in justfile:826 and
  `test_workflows.py:300`; `needs:` list in ci.yml:965; `ACCEPTANCE_OUTSIDE_DIRS` list.
- CR-599's allowlist check on the VSIX (O-42): the embed tgz is not a VSIX; only matters if the
  VSIX file list changes. Compare unpacked VSIX file lists with `scripts/unpack_vsix.py`.
- Windows host: `ci-embed` and the sample cannot run on Windows (preflight skips); `npm pack`, Vite
  and Chromium run in CI Linux. Local proof here is limited to the static checks and the package
  build (`npm run package:embed` works on Windows if the paths are handled).

## Smallest change

Reuse `index.ts` and `webHostBundleOptions`; the package script mostly copies and checks. The weight
is the sample app + 14 scenarios + `serve.mjs` + CI/docs plumbing. Suggested order: package script
and checks, api snapshot and release_notes rule, release/CI plumbing, sample, scenarios, docs,
requirements.

## Questions only the user can answer

None for the user. For the Foreman: item 1 (drop `packageEntry.ts`, entry is `index.ts`) and item 2
(inline StudioMode in `index.d.ts`).

## Evidence plan

Kind: build/CI plumbing plus a sample app. Evidence: `just package-embed` output (file listing of
the unpacked .tgz, check logs, name/version, sizes) and `size.json`; `just embed-api-check` green and
red on an edited snapshot; the pytest runs of `test_release.py` and `test_workflows.py`; the VSIX file
list compared with `scripts/unpack_vsix.py` (before/after, text); screenshots of the sample per
step under `out/reports/embed/` (Playwright, as the spec says; project screenshot guideline to be
read by the coder, no username/home folder in images). Cannot be shown on this Windows machine:
`just ci-embed` end to end and the `embed` CI job (Linux only); say so in the handback.
