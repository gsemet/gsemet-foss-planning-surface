# Investigation, CR-634 CFM specification (read only, at worktree head 8840e0af)

## Kind of change
Documentation plus site build plus tests plus requirements. No change to `src/`; the format and renderer stay as they are.

## Files and entry points (verified present)
- New content: `docs/cfm/0.1/index.md`, `docs/cfm/0.1/files/`, `docs/cfm/0.1/_schema/`, `docs/cfm/LICENSE`.
- `test/site/buildSite.ts`: `renderedMarkdownFiles()` (line ~339) must skip `docs/cfm/`; `main()` (line ~347) calls the new `test/site/cfmSpec.ts`; the manifest is written by the `site-manifest.json` writer (~line 315-323).
- `test/site/siteHead.ts` (`headTags`): add the alternate link param. `test/site/siteHeader.ts`: add CFM between How we test and Gallery (nine links; the doc comment lists them too).
- `test/site/socialCard.ts`: `SocialCard`, `simpleCard`, `cardDocument`, `writeCardPictures`, reused for the two CFM cards.
- `test/host-web/hostPage.ts`: serves the web host (`out/embed/host/`), imports `after` from `node:test`, so the server part moves to a module without `node:test`; `hostPage.ts` keeps its API. The PAGE `files` has read/list/url but NO `find`; the capture needs `find` (docs/embed/README.md line 87), so the shared page gets a `find`, and `url` must give real addresses for `files/` pictures.
- New: `test/site/cfmCapture.ts`, `test/site/cfmSpec.ts`, `test/site/cfmSpec.browser.test.ts`, `test/core/render/cfmSpecExamples.test.ts`, `test/core/render/cfm-spec-examples/0.1.json`. `test/core/render/writingSkill.test.ts` (389 lines) holds the example-rendering helpers to share.
- `justfile`: `site-assemble` (l.452) and `ci-gallery` (l.843) get `npm run bundle` then `npm run bundle:web-host` before `npm run site`; `ci-viewer-graph` (l.597) gets them between compile and tests. `package.json` line 489 `test:viewer-graph`: add the new browser test (out/test/site/cfmSpec.browser.test.js). `ci.yml` line ~425 comment only.
- `.vscodeignore`: has per-folder lines (`docs/*.md`, `docs/embed/**` ...); add `docs/cfm/**`. Check `scripts/package-content-allowlist.txt` stays valid (evidence 9).
- Docs to update: `docs/how-we-test.md` (lines 56, 155-160, 359-377, and the not-the-editor use case list near 74-77), `CONTRIBUTING.md` (~474-498 viewer-graph text, plus the new version rule), `AGENTS.md` (one guideline line), `.agents/glossary/common.md` (Actors line 9, Site header entry), `requirements/guidelines/project.guidelines.md` (Actors at 264, Benches, Scenario and path markers).
- Requirements: `scripts/check-marker-companions.mjs` line 68 `ACCEPTANCE_OUTSIDE_VSCODE` and its failure message (and its header comment line ~40); new StRS and 4 SwRS in `requirements/tiers/{strs,swrs}/delivery/` (last ids today StRS DELIV-003, SwRS DELIV-034; take ids from `okfreq new`, and run `just requirements-ids-check` since other batch-15 CRs add ids); edit SwRS-DELIV-013 plus `test/site/siteTheme.test.ts`, `test/site/siteLinks.test.ts`; `just requirements-update` and a `requirements/tiers/log.md` entry.

## Smallest change
1. Write the spec source with the examples, and the expected-results JSON.
2. The example test (pure `renderPreviewDocument`, in `just check`).
3. The capture module and the build module `cfmSpec.ts` (HTML page, two `.md` twins, copied `files/` and `_schema/`, buttons, cards).
4. The browser test and the `justfile`/`package.json` wiring.
5. Navigation, `.vscodeignore`, requirements, docs lines.

## Facts found that the spec does not state
- A readiness signal exists per diagram: `data-render-state` = `rendered`, `error` or `unavailable` (`src/page/modules/*Preview.ts`, `diagramRuntime.ts`, `exportSnapshot.ts` `isPending`). I found no page-level "ready" flag: the capture should wait for `[data-render-state]` of every diagram to be final plus the frame content, never a delay. Confirm in the coder's first pass; if none, build the wait in the capture from these attributes.
- Locator `startStudio` in hostPage waits for `[data-sphinx-preview-content], main, h1, p`: too weak for the capture.
- The web host starts with the theme Cream when none is stored (spec fact); `theme` option in `StudioConfig` is only light/dark: check how to request Cream.
- Site pages are rendered without the page script (`renderMarkdownBody`), so Markdown beside a picture is the committed text shown in a code block, and the right side is the `<img>`.

## Risks
- Window of other batch-15 CRs: the same requirements and comment code (spec says re-check names at head). Also CR-623 and CR-624 (DELIV wording). Rebase early.
- The number "eight links" and the header list recur in: `siteHeader.ts` comment, `siteTheme.test.ts`, `siteLinks.test.ts`, `common.md` Site header, DELIV-013, and maybe `docs/` text. Search "eight" and "Performance and Requirements" before finishing.
- `check-file-sizes`: new test files must stay below the ratchet (`scripts/file-size-baseline.json`); split the JSON and helpers early. `just check-imports` boundaries: `test/site` importing from `test/host-web` or `test/core` shared helpers must be allowed.
- `npm run bundle:web-host` stops if `npm run bundle` has not run: order matters in all three recipes. Windows preflight skips the Chromium jobs, so evidence 1 needs `just site-assemble` and `just ci-viewer-graph` by hand.
- Prettier/format or markdown checks may rewrite `docs/cfm/0.1/index.md`; the `.md` twin must equal the source byte for byte (line endings: check `.gitattributes`, the test must read bytes).
- Every example is rendered twice (unit test and Chromium); runtime of `viewer-graph` (1 min 46 s to 2 min 30 s today, limit 15 min) must be measured.
- Example content hazards: no network (no remote image), no personal data, only `example.com` addresses, no legacy comment format text.
- The differences-from-GFM rows must be re-verified at the head (spec says so); CR-623 list may have another entry: report to the Chief of Staff, do not add.
- The spec sentence "a target on an element of a diagram is not defined" depends on the backlog item `comments-on-an-element-of-a-diagram` not being merged: grep `kind="diagram"` in `src/core/comments` at the head before writing.

## Questions only the user can answer
None. The spec says none; the acceptance of the new StRS is already given (answer 27).

## Evidence plan
Kind: documentation, build and tests; the visible product is a published web page.
- Spec evidence 1-3: command output logs (`just preflight`, `just site-assemble`, `just ci-viewer-graph`) and the three-plus-two failure demonstrations pasted as test output, each tried and undone.
- Screenshots (evidence 7): taken with the site's own Chromium capture (Playwright via `test/page/chromiumPage.ts`) of the built pages from a temporary build folder, stored in the CR `evidence/` folder; checked for username and home path (floor 8). Wide and narrow viewport, social picture at 1200x630 and at phone size.
- CI evidence (4, 8): `viewer-graph` log and duration, `heavy=true` dispatch artifact `studio-site`.
- Cannot be shown locally: Ubuntu fonts and Chromium, `pages.yml` build, public address, `.md` content type on GitHub Pages, the card as X shows it (after release).
