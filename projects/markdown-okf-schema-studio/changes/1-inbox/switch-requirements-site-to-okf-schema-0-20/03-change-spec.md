# Switch the requirements site to okf-schema 0.20 chunks

## Goal

The published requirements site (`out/site/requirements/`, "Requirements" in the site navigation)
stops being drawn by Studio's own viewer (`test/site/requirementsViewer/`). It is rebuilt from the
embeddable chunks that okf-schema 0.20.0 writes (`okfreq generate-report --html-chunks`), wrapped in
Studio's site layout, and kept as close as possible to the current site: the same pages at the same
addresses, the cream look, light mode only. The owner's go (2026-12-18, CoS chat): "quand la 0.20
sera dispo tu feras la transition dessus et tu retireras ton site pour utiliser les chunks et
reconstruire au maximum le même site".

Requirement texts do not change (`01-intent.md`, out of scope). The requirements stay true of the
new site; see "Requirements" below and question 1.

## Precondition: okf-schema 0.20.0 on PyPI

At spec time (2026-12-18) okf-schema's `main` holds the 0.20.0 version commits (`3265d2e chore:
version 0.20.0`, release notes `docs/releases-notes/2026-12-18-v0.20.0/`), but origin has no
`v0.20.0` tag and PyPI serves 0.19.0. The coder's first step checks that `okf-schema==0.20.0` (with
the extra `diagrams`) is installable from PyPI. If it is not, the coder changes nothing, the CR waits,
and the Driver says so (`01-intent.md`). No install from git or from a local checkout (constitution,
section 5).

## What changes

### Dependency

- `pyproject.toml`, group `requirements`: `okf-schema>=0.19.0` becomes `okf-schema[diagrams]>=0.20.0`
  (`02-answers.md` 2 and 5). `uv.lock` is refreshed for it (`uv lock`), nothing else upgraded.
- The extra brings Python Playwright (`playwright>=1.66.0`); the group `docs` already pins
  `playwright>=1.64.1`, and the resolved version must satisfy both.

### Scope list moves to `requirements/config.yml`

- Each of the 13 scopes of `requirements/config.yml` gains `title` and `description` (okf-schema
  0.20's `config.yml` keys), with the text of `SCOPES` in `test/site/requirementsViewer/scopes.ts`
  (`title`, and `holds` as `description`), word for word; `delivery` gains `apart: true`. The order of
  the file stays the order of the areas (0.20 reports scopes in file order, `apart` last).
- `test/site/requirementsViewer/scopes.ts` is deleted. The check of `scopes.test.ts` (the list agrees
  with `config.yml` and with the "Scopes" table of `requirements/guidelines/project.guidelines.md`)
  keeps its intent: it reads the titles and descriptions from `config.yml` and compares them with the
  guideline table. Its new place is the coder's choice under `test/site/`.
- `just requirements-lint` stays green: `okfreq validate` checks the new keys, and `okfreq lint`
  gives no W005 (every described scope has requirements).

### Chunks generation

- A new justfile recipe (name of the coder's choice, for example `requirements-chunks`) runs
  `okfreq generate-report requirements --html-chunks out/reports/requirements/chunks --folder-links
  --require-diagrams` (`02-answers.md` 2 and 3: the current site links folders, `dirLink` in
  `test/site/requirementsViewer/urls.ts`, so `--folder-links` applies to every page).
- It runs before `npm run site` where the site is built: `site-assemble`, `just site` and
  `ci-gallery` (`justfile`, around lines 452 and 845). It is not added to `requirements-report`,
  which the `static` job runs without Chromium.
- The site build checks the manifest first (`manifest_format` is `okfreq-report-manifest`,
  `format_version` is 1) and stops with the embedding guide's message
  `okfreq report manifest: format <n> is not supported by this site (supported: 1).` on any other.

### The site wrapper (replaces the viewer)

New code under `test/site/` (a new folder, for example `test/site/requirementsSite/`, the name is the
coder's) that reads `out/reports/requirements/chunks/manifest.json` and, for each entry of `pages`:

- writes `out/site/requirements/<path>/index.html` at the same address as today
  (`requirements/`, `requirements/<scope>/`, `requirements/<scope>/<ID>/`);
- wraps the body in the site's own page: `siteHead.ts` head tags, `siteHeader.ts` header, the
  breadcrumb from `breadcrumb`, the History checkbox (`#history`) and the Search controls (`#search`,
  `#search-open`, `#search-close`, `#q`, `#results`) in the places the current viewer has them, and the
  footer with the commit and generation date as `shell.ts` writes it today;
- takes the tab title and description from `title` and `description`, escaped, and keeps the social
  card tags of each page (`socialMetaTags` of `test/site/socialCard.ts`) with the share title and
  picture of its category;
- copies `viewer.css`, `viewer.js` and `search-index.js` of the chunks to `out/site/requirements/`,
  `viewer.css` linked before the site stylesheet;
- keeps `out/site/requirements.html`, the redirect of the old address (`redirectDocument` in
  `write.ts` today), with the tags of the home;
- writes the category pictures `requirements/og/*.png` (`writeCardPictures`) from the manifest's
  `scopes` and `figures` instead of the deleted model.

`test/site/buildSite.ts` calls the wrapper instead of `writeRequirementsViewer`. `test/site/perfPage.ts`
links a KPI row to its requirement's page through the manifest's `requirements[<ID>].path` instead of
`ViewerModel` and `requirementDir`; the links it writes stay the same addresses.

### Cream look

- A stylesheet of the site sets the `--okfreq-*` settings on `.okfreq-report` and
  `.okfreq-report.search` (`02-answers.md` 1): `--okfreq-bg`, `--okfreq-paper`, `--okfreq-soft`,
  `--okfreq-line`, `--okfreq-faint`, `--okfreq-code-bg`, `--okfreq-quote-bg`, `--okfreq-alt`; and, so that
  the look is the current cream rather than the chunks' neutral defaults (the 0.20 embedding guide,
  "Colours": ink, link and focus default to black and greys), `--okfreq-ink`, `--okfreq-link`,
  `--okfreq-focus`, the path and kind colours `--okfreq-p1` to `--okfreq-p3`, `--okfreq-nom`,
  `--okfreq-bnd`, `--okfreq-ref`, `--okfreq-kt`, and the scope colours `--okfreq-area-1` to
  `--okfreq-area-12` and `--okfreq-area-apart` from `AREA_COLOURS` and `APART_COLOUR` of today's
  `model.ts`, in the order of the areas.
- Each value comes from `SITE_TOKENS` of `test/site/siteTheme.ts` (the `--okfreq-<name>` setting takes
  the site token `--<name>`), generated from it, not copied by hand, so the existing drift test of
  SwRS-MDOKFSTUDIO-DELIV-013 S4 still catches a token that drifts from the extension. The
  `--okfreq-diagram-*` settings are left to their defaults, which follow the report colours set above
  (0.20 guide, "Diagrams").
- The fonts are set through `--okfreq-serif`, `--okfreq-sans`, `--okfreq-mono` from the site's own
  font stacks (`FONTS` of `siteTheme.ts`).
- No dark palette and no theme switch (`02-answers.md` 1; SwRS-MDOKFSTUDIO-DELIV-013). The request's
  "light and dark" comparison is replaced by the answers' light-only one.
- Where a site rule of its own class reaches the report (the guide's "known limit"), the coder
  corrects it with a selector that names `.okfreq-report`, as the guide says, never with `!important`.

### Diagrams

- The use case diagrams are the SVG okf-schema draws at generation time (`<figure class="ucd">`, colours
  as `var(--okfreq-diagram-*)`), so the site no longer draws them (`02-answers.md` 2). Checked at spec
  time: okf-schema `main` has `588bb22 feat(okfreq): draw use case diagrams as SVG with themable
  colours`, and `--require-diagrams` exists. If the published 0.20.0 does not draw them, the Mermaid
  step stays and the PR says so; the owner then decides (`02-answers.md` 2).
- When the SVG replaces it: `test/site/requirementsViewer/useCaseDiagram.ts` and its test are
  deleted, with the site's Chromium diagram build. Mermaid stays a dependency of the extension
  (`package.json` `mermaid`, used by the preview): only the site's use of it goes.
- `npm run check:diagrams` (`scripts/check-use-case-diagrams.mjs`, a step of `requirements-lint`) is
  not the site and stays. `test/build/checkUseCaseDiagrams.test.ts` imports `parseUseCaseDiagram`
  from the deleted file; it keeps its intent ("the lint checks exactly what the site draws") by
  comparing the script's extraction with the source the site now draws, the manifest's `diagram` of
  each use case, or with a copy of the extraction inside the test file if the manifest is not
  available to unit tests (the coder says which, and why, in the PR).

### Deleted with their tests (`02-answers.md` 5)

Under `test/site/requirementsViewer/`, every file the chunks replace: `model.ts`, `pages.ts`,
`home.ts`, `layout.ts`, `metroShapes.ts`, `mainPaths.ts`, `cards.ts` (once the pictures come from the
manifest), `searchIndex.ts`, `shell.ts`, `urls.ts`, `write.ts`, `viewer.css`, `viewer.js`,
`useCaseDiagram.ts` (see "Diagrams"), `scopes.ts`, `fixture.ts` and `realExample.ts` when nothing
uses them, and their tests (`*.test.ts`, `metroMap.browser.test.ts`, `idLayout.browser.test.ts`).
A file the wrapper still needs is kept or moved, not rewritten for its own sake. The folder is
removed if empty.

Tests outside the folder that use it are rewritten against the new site, keeping each assertion's
intent (constitution, section 3): `test/site/siteLayout.browser.test.ts` (the requirements home and
behaviour page guards), `test/site/siteLinks.test.ts`, `test/site/siteTheme.test.ts`,
`test/site/perfPage.test.ts`. An assertion that no longer holds because the page is now okfreq's is
named in the PR with why.

### CI and justfile

- `package.json` `test:viewer-graph` loses the deleted browser tests; the job `viewer-graph` keeps its
  name (it still runs the gallery, video gallery, site layout and CFM browser tests). `ci-viewer-graph`
  keeps `just requirements-report-json` only if a remaining test reads it; its comment
  (`justfile` around line 596) and the comment of the job in `.github/workflows/ci.yml` (around line
  422) say what it runs now. Rules: `.agents/guidelines/ci.guidelines.md`.
- `ci-gallery` (job `gallery`) and the site recipes run the chunks recipe; the job already runs
  `just dev-ci visual`, which installs Python Playwright's Chromium (`uv run --no-sync --group docs
  playwright install --with-deps chromium`). Whether `okfreq` finds that Chromium on the CI runner,
  with the version the `requirements` group resolves, only the job's first run proves; locally the
  coder proves it on Linux (Windows `preflight` skips `ci-gallery`).
- `just dev` installs the new group content (the extra) with no new step; if Chromium for Python
  Playwright is not installed by it today on a contributor machine, the site build fails with
  okfreq's `--require-diagrams` message, which names the fix.
- File-size baseline, unused exports (`knip`) and the dependency-cruiser rules stay green; the
  baseline only shrinks.

### Documentation

- `CONTRIBUTING.md` (around line 594: the requirements site is written from okfreq's chunks by the
  new wrapper, with the recipe that writes them) and `docs/how-we-test.md` (lines around 150, 295, 348:
  the browser tests of `test/site/requirementsViewer` and "the areas of the requirements viewer").
- `requirements/guidelines/project.guidelines.md` line 115 names
  `test/site/requirementsViewer/mainPaths.ts`: it names the parser that reads Main paths now
  (okfreq, and `scripts/check_main_paths.py` for the lint).
- `AGENTS.md` "Structure" if it names the viewer (it does not today).

### Requirements

- SwRS-MDOKFSTUDIO-DELIV-001, -007, -008, -009, -010, -011, -012, -013, -014, -016, -017, -018 and -036
  have `implemented_in_files` / `tested_in_files` in the deleted files. Their `@implements_req` and
  `@tests_req` markers move to the wrapper code and to the tests that check the built site, in the
  same commit as the move (constitution, section 1); `just requirements-update` regenerates the
  generated fields. No requirement text changes.
- The coder checks each scenario of those 13 SwRS against the new site, at the head under test, and
  lists the result in the PR (one line per SwRS: holds, with the test that checks it; or does not
  hold, with what differs). A scenario that does not hold is not covered by editing the SwRS: the
  coder stops and the Driver asks (question 1).
- A dated entry in `requirements/tiers/log.md` (requirements markers moved to the new site; no text
  changed), per `requirements/guidelines/project.guidelines.md`.

## Out of scope

- Any change of a requirement's text (`01-intent.md`).
- Dark mode and a theme switch (`02-answers.md` 1).
- Any performance claim (`02-answers.md` 6).
- Changes to okf-schema itself; a gap found in the chunks is reported to the okf-schema CoS through
  the Chief of Staff, not patched in Studio by rewriting bodies beyond what the guide allows
  ("Transforming the bodies").
- The other pages of the site (README, gallery, videos, performance, CFM) beyond the links
  `perfPage.ts` writes.
- Mermaid as a dependency of the extension.

## Placement

batch-15, after the release stack; it does not hold CR-640. If it is not ready, it is not in 1.18.0
(`02-answers.md` 7).

## Evidence

1. PyPI check: the output of the install of `okf-schema[diagrams]==0.20.0` from PyPI, and the
   `okfreq --version` of the environment, in the PR.
2. Before and after, light mode, 10 pages (`02-answers.md` 4): the current site built at the base
   commit (`origin/main` before the change) and the new one at the head under test, each served from
   `out/site/`, captured in Chromium at the same width (1280 px) and full page. The 10 pages: the
   requirements home; two scope pages, one product scope and `delivery` (apart);
   `requirements/embed/StRS-MDOKFSTUDIO-EMBED-001/` (5.93 % in the trial); one use case with a
   diagram; one with two or more Main paths sharing a state; one without Main paths; one behaviour
   with a table scenario; one exempt behaviour; one behaviour with a retired requirement under History.
   For each: the pixel-diff percentage, the before, after and diff images in the PR, and a list of the
   differences. Wording and kind tags may differ (`02-answers.md` 4); any other visible difference is
   listed with its cause.
3. Addresses: a script lists every `index.html` under `out/site/requirements/` before and after; the
   after list holds every page of the before list for an active requirement (no lost address), and
   `out/site/requirements.html` still redirects to `requirements/`. Link check of the built site
   green (the site's existing link test).
4. Manifest check: a test feeds the build a manifest with `format_version` 2 and sees the build stop
   with the guide's message (a prepared manifest, the one case the shipped chunks cannot hold), paired
   with the build from the real chunks of the head under test.
5. Behaviour in Chromium on the built site (the embedding guide's "Checks", light only): History on
   shows retired entries and survives a reload, off hides them; Search opens by button and `/`, finds a
   requirement by full ID, short ID and bare number (SwRS-MDOKFSTUDIO-DELIV-017), follows a result,
   closes on Escape; Play walks a path, and does nothing with reduced motion (SwRS-MDOKFSTUDIO-DELIV-016);
   a diagram shows in the cream colours; below 760 px the map becomes a list and the page has no
   horizontal scroll; no console error on the 10 pages.
6. Cream: the drift test of SwRS-MDOKFSTUDIO-DELIV-013 S4 reads the `--okfreq-*` block the build
   writes at the head under test and compares each value with the extension's cream block.
7. Requirements: the per-SwRS list of "Requirements" above; `just requirements-lint` and
   `just requirements-update` clean (no diff after update).
8. `just preflight` passes (on Windows its static and security stages; CI runs the others), and on a
   branch the heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`) with the jobs `gallery`
   and `viewer-graph` green: the first proof that okfreq draws the diagrams with the runner's Chromium.
9. Deleted files: `git diff --stat` of the PR shows the removed files of `test/site/requirementsViewer/`
   and no remaining import of them (`rg "requirementsViewer/"` returns only paths the PR keeps on
   purpose, each named).

## Questions for the Chief of Staff

1. A scenario of one of the 13 site SwRS that the new site does not meet as written (candidates seen
   at spec time, unverified: SwRS-MDOKFSTUDIO-DELIV-001 S3 and SwRS-MDOKFSTUDIO-DELIV-011 S2, the home
   and the search index when the report is missing; SwRS-MDOKFSTUDIO-DELIV-018, the full ID in the
   eyebrow and the pager; SwRS-MDOKFSTUDIO-DELIV-001, the chain drawing and the example card): the
   constitution (section 1) says the SwRS must then describe what the site does, and `01-intent.md`
   puts requirement texts out of scope. Which wins for this CR: (a) the wrapper restores the
   behaviour, (b) the SwRS text is updated in this CR as an exception, or (c) the CR stops and a
   follow-up CR (here or in okf-schema) is filed?
2. The markers of behaviours now produced by okf-schema (map, Play, search, History, scenario lists)
   go on Studio's wrapper code that calls okfreq and writes the page, and their tests check the
   built site. Is that the anchor the owner wants, or should those SwRS take an `annotation_exemption`
   naming okf-schema as the producer?
3. The extra `--okfreq-*` settings beyond the eight of `02-answers.md` 1 (ink, link, focus, path,
   kind, scope colours and fonts) are taken so the look stays the current cream (`01-intent.md`); the
   coder drops any the pixel diff shows is not needed. Confirm, or limit them to the eight.
