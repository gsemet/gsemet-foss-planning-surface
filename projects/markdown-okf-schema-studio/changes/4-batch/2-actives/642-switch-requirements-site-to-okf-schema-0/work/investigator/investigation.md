# Investigation CR-642: switch the requirements site to okf-schema 0.20 chunks
Smallest change: bump to `okf-schema[diagrams]>=0.20.0`; add `title`/`description`/`apart` per scope to `requirements/config.yml`; one justfile recipe writing the chunks, run before `npm run site`; one wrapper folder under `test/site/` (manifest check, page frame, assets, redirect, cards); then delete `test/site/requirementsViewer/` and move the markers.
## Risk 1 (blocking): okfreq 0.20.0 rejects the current bundle
`validate` gives 2 errors and `lint --check` fails: SwRS GFM-004 and GFM-012 carry a list `superseded_by`, and `requirements/tiers/_schema/base.schema.yaml` (line 152) declares it as a list. OKF 0.3 wants one path in `superseded_by`, the rest in `replaced_by`, and `status: deprecated`. `update-coverage --check` also says "2 files would change" (cause not isolated). This conflicts with "no requirement text changes" and "`requirements-lint` stays green".
## Question 1 (user): may the CR migrate the frontmatter of the 2 retired SwRS and the base schema (no normative text touched)?
## Risk 2: the home title comes from the folder name unless one `project` value is in the frontmatter ("Requirements of batch-15-CR-642" locally); the wrapper must set the title itself.
## Risk 3: gaps against SwRS scenarios (DELIV-001 S1 coloured code, S3/S6 and 011 S2 missing-file cases, 014 S3 error text, 018 title forms, 013 S2 stylesheet start): the wrapper restores them or the coder reports a gap (CoS answer 8).
## Risk 4: Python Playwright 1.65.3 -> >=1.66.0 through the extra; Chromium revision may change, `just dev` reinstalls it. Chunk generation takes 1m44s with Chromium.
## Risk 5: `test/build/test_workflows.py` pins the `ci-viewer-graph` and `site-assemble` recipe texts (lines 435-450, 893-898); `localStorage` key changes from `req-history` to `okfreq-history`.
open: Question 1 only.

## Files and entry points
Paths below are relative to the worktree. `req/` is `test/site/requirementsViewer/`.

The viewer folder has 37 files, about 5237 lines.
- Source: `cards`, `fixture`, `home`, `layout`, `mainPaths`, `metroShapes`, `model` (607 lines: `AREA_COLOURS`, `APART_COLOUR`, `TRACE_FILE_NAME`, `REQUIREMENTS_REPORT_PATH`, `loadRequirementsModel`, `ViewerModel`), `pages`, `realExample`, `scopes`, `searchIndex`, `shell`, `urls`, `useCaseDiagram`, `viewer.css`, `viewer.js`, `write`.
- Tests: `bundle`, `cards`, `gfmEvidence`, `home`, `idLayout.browser`, `mainPaths`, `metroMap.browser`, `metroMap`, `model`, `pages`, `scopes`, `search`, `searchMatch`, `shareText`, `useCaseDiagram`, `write`.
- `shell.ts` holds the frame to rebuild in the wrapper: `siteHeader(page, {lead: history checkbox, middle: crumbs, trail: History label + Search button})`, the footer ("okfreq report generated <date> at commit <sha8>"), the `#search` dialog, `shareCard`.
- `write.ts` holds `writeViewerPages`: `viewer.css` is `SITE_CSS` + viewer.css + `EXAMPLE_CODE_CSS`, and it writes the `out/site/requirements.html` redirect.
- `cards.ts` makes `area-<id>.png` and `areas-card.png` (apart areas are skipped today; check "before" for `delivery`).

Importers outside the folder (found by search):
- `test/site/buildSite.ts` (lines 15-16, 324, 385): `loadRequirementsModel`, `REQUIREMENTS_REPORT_PATH`, `writeRequirementsViewer`, and the model passed to `perfPageBody`.
- `test/site/perfPage.ts` (`ViewerModel`, `requirementDir`, `titleCell` via `model.byId`) and `perfPage.test.ts` (fake model): switch to `manifest.requirements[<ID>].path`.
- `test/site/siteTheme.test.ts`: imports `categoryCardBody`, `levelCardBody`, `viewerDocument`; line 87 reads `viewer.css` for the `.crumbs` rules; holds the DELIV-013 S4 drift test.
- `test/site/siteLinks.test.ts` (`viewerDocument`).
- `test/site/siteLayout.browser.test.ts`: fixture, `TRACE_FILE_NAME`, `realExample`, `viewerPages`, `writeViewerPages`; tests at lines 233 (area table), 269 (Tested-by margin DELIV-009#S5), 298 (ten cards DELIV-001#S5), 323 (radio example DELIV-001#S1).
- `test/build/checkUseCaseDiagrams.test.ts` (`parseUseCaseDiagram`, about line 120); comment in `scripts/check-use-case-diagrams.mjs` line 8 (`npm run check:diagrams` lives in `requirements-lint`: keep or retire with `useCaseDiagram.ts`, decide in the spec round).
- `package.json` line 489: `test:viewer-graph` lists `metroMap.browser` and `idLayout.browser`. Both go away with their files, so the `viewer-graph` CI job and `ci-viewer-graph` recipe need a decision.
- Docs: `CONTRIBUTING.md` (521, 594-604), `docs/how-we-test.md` (150, 295, 342-348), `requirements/guidelines/project.guidelines.md` line 115 (names `mainPaths.ts`), `requirements/tiers/log.md`. `requirements/id-mapping-2026-12.md` is historic. `.agents/skills/okfreq*` and `requirements.guidelines.md` were not checked against 0.20.

Justfile and CI (line numbers in the worktree):
- `requirements-lint` (about 261) runs `check_main_paths.py` and `npm run check:diagrams`, which depend on the viewer code.
- `requirements-report-json` (277) and `requirements-report` (283) write the JSON, the md and `requirements-trace.json`. The JSON report is `format_version` 3 in 0.20.
- `site-assemble: requirements-report` (452) runs compile, bundle, bundle:web-host, `site:gallery`, `site`; `site: e2e site-assemble`; `site-from-run` calls `site-assemble`.
- `ci-viewer-graph` (599) runs `requirements-report-json` and `test:viewer-graph`.
- `ci-gallery` (845) runs `requirements-report` first; `.github/workflows/ci.yml` line about 999 and the `viewer-graph` job about line 422; `pages.yml` runs `site-assemble` and `site`.
- `dev` and `dev-ci` run `uv sync --group docs --group release --group requirements` and install Playwright Chromium from the docs group.
- `pyproject.toml` line 10 (`okf-schema>=0.19.0`); the docs group has `playwright>=1.64.1`; `uv.lock` has 1.65.3.

SwRS markers of the 13 DELIV SwRS (`requirements/tiers/swrs/delivery/`):
- 001: implemented in `req/home.ts`, `req/model.ts`; tested by `req/home.test`, `req/model.test`, `req/write.test`, `siteLayout.browser.test`.
- 007: `req/pages.ts`; `req/home.test`, `req/pages.test`.
- 008: `req/layout.ts`; `req/mainPaths.test`, `req/metroMap.browser.test`, `req/metroMap.test`, `req/pages.test`.
- 009: `req/model.ts`, `req/pages.ts`; `req/bundle.test`, `req/model.test`, `req/pages.test`, `siteLayout.browser`.
- 010: `req/model.ts`; `req/model.test`, `req/pages.test`.
- 011: `req/searchIndex.ts`; `req/search.test`, `req/write.test`.
- 012: `req/cards.ts`, `req/shell.ts`, `req/write.ts`, `test/site/socialCard.ts`; `req/cards.test`, `req/shareText.test`, `req/write.test`.
- 013: `test/site/buildSite.ts`, `siteTheme.ts`; `req/write.test`, `siteLayout.browser`, `siteLinks.test`, `siteTheme.test`.
- 014: `req/useCaseDiagram.ts`; `req/pages.test`, `req/useCaseDiagram.test`.
- 016: `req/viewer.js`; `req/metroMap.browser.test`.
- 017: `req/viewer.js`; `req/searchMatch.test`.
- 018: `req/pages.ts`; `req/cards.test`, `req/idLayout.browser.test`, `req/pages.test`.
- 036: `req/pages.ts`; `req/model.test`, `req/pages.test`.
- Also carrying markers in the folder, outside the 13: DELIV-015 (`checkUseCaseDiagrams.test`), DELIV-023 and 025 (`buildSite.ts`, `perfPage`), `SwRS-X-001` (fixtures). Check them when the files go.
- Scenarios whose behaviour moves into okfreq (016 metro map, 017 search matching, 008 layout, 014 diagram) will have wrapper tests only on the host side (hooks, assets, drift). Wording is not rewritten (CoS answer 9), so each such scenario needs a wrapper test that really shows it in Chromium, or a reported gap.
- `requirements/config.yml`: 13 scopes with `id_token`, `folder`, `source_dirs`, `test_dirs`; `gfm`, `preview`, `embed` and `delivery` list `test/site` as a source dir, so a new `test/site/<wrapper>/` folder is covered with no config change. There is no `title`, `description` or `apart` key yet.

## 0.20.0 chunks manifest (scratch install, read only)
Scratch: `work/scratch/okf020/` (uv venv, Python 3.12, `okf-schema[diagrams]==0.20.0`, playwright 1.66.0) and `work/scratch/chunks/` (14 MB, 743 files, generated from the worktree bundle with `generate-report requirements --html-chunks ... --folder-links --require-diagrams`, 1m44s). `okfreq --version` is not an option; the version shows in `manifest.generated_by`.
- Top keys: `manifest_format` ("okfreq-report-manifest"), `format_version` (1), `generated_at`, `generated_by` {tool, version}, `title`, `figures`, `links` ("folder"), `assets`, `scopes[]`, `pages[]`, `requirements{}`.
- `scopes[]`: `id`, `title`, `description`, `description_html`, `apart`, `colour`, `path`, `figures`. Titles equal the id until `config.yml` has `title`.
- `pages[]` (739: 1 home, 13 scope, 105 use-case, 620 behaviour): `path`, `level`, `id`, `title`, `description`, `scope`, `colour`, `breadcrumb[{text,target}]`, `body`, `diagram`. The behaviour `title` is the plain title: the wrapper builds "Behaviour <ID>: <title>" for the tab and share title.
- `requirements{ID}`: `scope`, `path`, `active`, `file`, `implemented_in_files`, `tested_in_files`, `known_issues`. The 2 retired SwRS have `path: null` (perfPage must handle it).
- Assets: `viewer.css` 54 KB, `viewer.js` 7 KB, `search-index.js` 298 KB. Hooks the host must give: `#history`, `#search` (class `okfreq-report search`), `#search-open`, `#search-close`, `#q`, `#results`. `/` opens search, Escape closes it.
- Colours are `--okfreq-*` properties on `.okfreq-report` and `#search` (16 area colours, `area-apart`, `p1`-`p3`, `nom`, `bnd`, `ref`, `kt`, `missing`, `count`, `shadow`, `shade`, fonts, `diagram-*`). The 18 `SITE_TOKENS` map one to one onto `--okfreq-<name>`.
- Host class rules (`.search`, `.box`, `.bar`, `.results`, `.btn`, `.crumbs`) can leak into the report: correct with selectors naming `.okfreq-report`, never `!important`. The old viewer's frame rules (`.crumbs`, `.sep`, `.btn`, `kbd`, `footer`, `.in`, `main` padding, `.hist`) need a new home in the wrapper stylesheet; `siteTheme.test.ts` line 87 reads them from `viewer.css` today.
- Seen in the output: the real example (DELIV-001) is plain `<pre>`, with no colour or line-number gutter; the `delivery` scope renders as `area-13` until `apart: true`; the home h1 is the folder name; links are folder style (`StRS-.../`).
- New unit tests need chunks: a small committed fixture made by okfreq, or real generation (1m44s plus Chromium). The coder chooses; the manifest format-2 test needs only a hand-written manifest.

## Risks (more)
- Value derived from a changed value (found by searching the old value): `AREA_COLOURS`/`APART_COLOUR` move to the generated `--okfreq-area-*` settings; `req-history` key; `REQUIREMENTS_REPORT_PATH` and `TRACE_FILE_NAME` readers (`buildSite.ts`, `siteLayout.browser.test.ts`, CI `viewer-graph`); the page addresses `out/site/requirements/<path>/index.html` (must stay the same: perfPage, social cards, redirect, `siteLinks.test`).
- The `viewer-graph` job and the `test:viewer-graph` script lose both test files; spec round must say whether the job is deleted or re-pointed (the CR spec says delete the tests but not the job).
- `uv lock` may bump more than playwright; review `uv.lock` for jsonschema, click and ruamel.yaml changes that touch other groups.
- Windows `just preflight` runs only the static and security stages: the site build and `ci-gallery` are proven only by CI (`gallery`, `viewer-graph`, on a branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Evidence plan
Kind of change: build tooling and a rendered site with the same addresses and a new look engine (a visible change that must stay visually the same, plus tests).
Project rule: `.agents/guidelines/pull-request.guidelines.md` ("Screenshots in the PR"): the Verifier takes before on a detached worktree of the base and after at the pushed head, from a targeted run or the CI visual artifacts, and leaves them in `work/verifier/evidence/`. The plan below follows it.
1. PyPI install: already shown in this investigation (okf-schema 0.20.0, playwright 1.66.0); the coder repeats it with `uv lock` and `just dev`, and keeps the `uv lock` diff.
2. Before and after pages: build the site at the base (detached worktree) and at the head, serve `out/site` locally, and photograph in Chromium at 1280 px, full page, the same 10 pages: home, a scope page (an area and `delivery`), a use case page, a behaviour page (DELIV-009 for Tested-by, DELIV-001 for the real example), the perf page, the search dialog open, and the History panel. Make a pixel diff per pair and show the cream drift in the notes. A pixel-equal result is not expected (okfreq's pages differ); the list says which differences are accepted. Capture no username or home folder in an image.
3. Address list: `find out/site/requirements -name index.html` before and after, compared with `diff`; the redirect `out/site/requirements.html` kept.
4. Manifest format test: a hand-written manifest with `format_version` 2 must stop with `okfreq report manifest: format 2 is not supported by this site (supported: 1).`
5. Chromium behaviour checks on the built site: `/` opens search, Escape closes it, a search finds a requirement, History records a visited page, social tags and category pictures exist per page.
6. Cream drift test: DELIV-013 S4 (`siteTheme.test.ts`) passes against the generated `--okfreq-*` settings.
7. Per-SwRS list: for each of the 13 DELIV SwRS, the wrapper file and the test (or the reported gap), matching the marker lists above, plus `just requirements-update` and `just requirements-lint`.
8. `just preflight` (static and security on Windows) and the heavy CI jobs `gallery` and `viewer-graph` (or its replacement).
9. Deleted files: `git diff --stat --diff-filter=D` shows all 37 viewer files, and a search for `requirementsViewer` finds nothing outside history files.

Cannot be shown here: the 1m44s chunk run and the Chromium diagram drawing on the CI runner (Linux) before CI; Windows `preflight` skips `ci-gallery`. Not checked: the "before" build (not started), whether `update-coverage --check`'s 2 files are the same as the 2 retired SwRS, and the okfreq skills against 0.20.
