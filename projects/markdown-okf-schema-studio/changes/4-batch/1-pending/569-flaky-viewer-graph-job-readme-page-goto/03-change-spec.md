# viewer-graph: the site layout test sends no request off its server

## Goal

The `viewer-graph` CI job stops failing at random. Today the README picture table test of
`test/site/siteLayout.browser.test.ts` fails on any head with
`page.goto: Timeout 30000ms exceeded` when one of the three live badges at the top of `README.md`
(GitHub Actions CI badge, two img.shields.io badges) answers slowly: 5 red jobs out of 14 on
2026-12-08 (PRs 637 and 638, both events), as recorded in CR-564's diagnosis
(`../../4-batch/2-actives/564-integration-checkbox-toggle-render-timeo/work/debugger/diagnosis.md`).
After this change the test does not depend on any host outside the machine, so its result depends
only on the code under test.

## What changes

### `test/site/siteLayout.browser.test.ts` (the only file changed)

- In `withSite`, in the `open` helper (lines 110-116 at `afff5767`), before `page.goto`, the page
  gets a route on every request (`page.route("**/*", ...)`): a request whose origin is the test's
  local server (`origin`, `http://127.0.0.1:<port>`) continues; any other request is aborted
  (`route.abort()`). This holds for every page the file opens, not only `index.html`, so no request
  to an origin other than the test's local server leaves the browser in this test (answer 1).
- `waitUntil: "networkidle"`, the 30 s default timeout of `page.goto`, the `pageerror` check and
  every assertion of the file stay as they are (answer 2). The README test's assertions read only
  the local pictures of the Cream and Dark table (`images/...`, served by `serve` from the
  repository), so aborting the badges changes nothing they check. An aborted image fires no
  `pageerror`, so the `assert.deepEqual(errors, [])` check is unaffected.
- The file's header comment says, in one sentence, that requests to any other origin are aborted,
  so the test never waits on a host outside the machine.
- The `@tests_req SwRS-MDOKFSTUDIO-CORE-086#S5`, `CORE-082#S5` and `CORE-069#S5` markers stay on
  their tests unchanged.

### `README.md` and the published site

Unchanged: the badges stay as they are (answer 1). The fix is in the test, not the page.

### `test/site/videoGallery.browser.test.ts`: checked, unchanged (answer 3)

Its `withVideosPage` (line 111) also waits for `networkidle`, but its page loads nothing from
outside: `videos.html` is written by `writeFixtureSite` with `pageDocument("videos", "videos.html",
buildVideoGallery(listVideos(siteRoot)))`, without a social card, so its head holds only the
charset and viewport meta tags, the relative favicon link and the title (`test/site/siteHead.ts`
`headTags`); the styles are inline (`SITE_CSS`); the videos (`preload="none"`) and posters are
fixture files under the temp site root served by its own 127.0.0.1 server. `test/site/buildSite.ts`
and `test/site/videoGalleryPage.ts` contain no `http://` or `https://` URL. So the rule does not
apply there and the file is not touched. The Inspector confirms it in the evidence below. No other
file under `test/` waits for `networkidle` (`test/visual/capture.py` only mentions it in a comment).

## Decisions (from `02-answers.md`)

1. Fix the test, not the page: no request to an origin other than the test's local server leaves
   the browser in the site layout test; README badges stay as they are.
2. No raised timeout, no added retry, no weakened assertion.
3. `videoGallery.browser.test.ts` gets the same rule only if its page loads outside resources: it
   loads none (see above), so it is unchanged.
4. Test-only change: nothing under `src/`, `requirements/`, `sphinx/`, `scripts/`, `.github/`, the
   `justfile` or `package.json` changes. No SwRS changes, so no `requirements/tiers/log.md` entry;
   `just requirements-update` produces no diff. No release note (nothing shipped changes). Commit
   scope `test` per `.agents/guidelines/git-commit-allowed-scopes.md`.

## Out of scope

- The README badges, the site build (`test/site/buildSite.ts`) and the published pages.
- The other tests of the `test:viewer-graph` script (`metroMap`, `idLayout`, `galleryLinks`
  browser tests): none waits for `networkidle`, and none was seen failing on outside hosts.
- Any change to the `viewer-graph` CI job, the `ci-viewer-graph` justfile target or its timeouts.
- CR-564: it stays as diagnosed, its head unchanged.

## Evidence

1. The diff at the head under test touches only `test/site/siteLayout.browser.test.ts`
   (`git diff --stat origin/main...HEAD`).
2. Outside hosts cannot reach the result: with the head under test, run the site layout test
   (`fnm exec -- npm run compile`, then
   `node scripts/node-test.mjs viewer-graph out/test/site/siteLayout.browser.test.js` with
   `STUDIO_REQUIRE_CHROMIUM=1`) on a machine where the three badge hosts are unreachable or never
   answer (for instance a temporary local edit of that run only, kept out of the commit, that
   routes those hosts to a handler that never answers, as the diagnosis' `hang-external` probe
   did): all its tests pass, the README test in a few seconds instead of
   `Timeout 30000ms exceeded`. The worker states in the PR body how the hosts were made
   unreachable and the README test's duration before and after.
3. The README test still reads the shipped `README.md` at the head under test (`site()` renders
   `path.join(EXTENSION_ROOT, "README.md")`), so the badges are still in the page and are the
   requests aborted; the worker shows it once (for instance the aborted URLs printed in that local
   run, not committed).
4. `videoGallery.browser.test.ts` loads no outside resource: the worker records, in a local run
   not committed, the requests of `videos.html` (all on 127.0.0.1) and reports it in the PR body.
5. `just ci-viewer-graph` green locally, and the `viewer-graph` job green in CI on the PR
   (heavy run with `gh workflow run ci.yml --ref <branch> -f heavy=true` as the batch requires).
6. `just check` and `just preflight` pass (on Windows, preflight's static and security stages).
7. `grep -n "networkidle\|timeout" test/site/siteLayout.browser.test.ts` shows the same `goto`
   options as before: no timeout or retry was added.

## Questions for the Chief of Staff

1. Should the README test also assert, in the committed test, that the requests it aborted are
   exactly the outside ones (for example that every aborted URL has a non-local origin and at least
   one was aborted), so a future README without badges or a broken route is noticed? The answers
   do not ask for it; without it, the proof of the route stays in the local run of evidence 2-3.
