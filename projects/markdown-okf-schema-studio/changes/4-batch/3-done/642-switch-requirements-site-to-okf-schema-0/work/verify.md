# Verify CR-642: switch the requirements site to okf-schema 0.20 chunks

Result: VERIFIED (first normal pass; the PR description was not judged)
Head: 651829ea02989d22dda69acbd8729d8075b498ad
PR 747 (draft), rebased on origin/main 4d98eed4fd154c296e979eaed15d91998eb4adf6; worktree clean at that head.
open: UNVERIFIED (uncapturable, not blocking): the `gallery` CI job (okfreq finding the runner's Chromium through `ci-gallery`) is skipped on a PR and needs a heavy run; `viewer-graph` (same `just requirements-chunks` recipe, green at the head) is the nearest proof.
open: six scenarios the PR declares as known gaps (DELIV-001 S1, 001 S3, 011 S2, 014 S3, 036 S2, 008 S4): reported, left to the owner, no SwRS text edited, as the spec says. Not a failure of this CR.
Judged at 651829ea unless a claim names another SHA. Evidence: `work/verifier/evidence/` (pages, logs, reports); my scripts `work/verifier/{shoot.mjs,pixdiff.py,behave.mjs,behave2.mjs}`.

## C1 CI at the head (item 8) - proven

- `gh pr view 747 --json headRefOid` = 651829ea02989d22dda69acbd8729d8075b498ad.
- `gh pr checks 747`: pass = checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope. Skipping (heavy and release jobs, not run on a PR) = acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop.
- `$CHANTIER handoff CR-642`: "before first push at 651829ea: just check: pass"; static went red once on an esbuild SIGKILL (runner memory) and passed after `gh run rerun --failed`; the same step passed locally. I ran neither the suite nor `just check`.
- Long gate: none configured in chantier.yaml; the handoff leaves "long gate passed" for the steering session. Not mine to run.
- `gallery`: UNVERIFIED, see the head block.

## C2 Lock and dependencies (item 1) - proven

- `uv.lock`: okf-schema 0.19.0 -> 0.20.0, playwright 1.65.3 -> 1.66.0; the rest is the removal of the Python < 3.12 branches that follows `requires-python >=3.12` (backports-tarfile, importlib-metadata, zipp, sphinx 9.0.4, markers). No other package moved.
- `pyproject.toml`: `okf-schema[diagrams]>=0.20.0`. Installed in the worktree: okf-schema 0.20.0, Python playwright 1.66.0, node playwright-core 1.66.0 (pinned exact in package.json and the lock, so node and Python want the same Chromium build).

## C3 Pages keep their addresses (item 3) - proven

- Built `out/site` before (detached worktree at 4d98eed4, path `...worktrees/batch-15-CR-642-before`, left in place) and after, with `npm run site` (the e2e gallery step needs CI reports, skipped for both sides).
- 748 `requirements/**/index.html` on each side; `diff` of the sorted lists: identical (`evidence/addresses-before.txt`, `addresses-after.txt`).
- Only other differences: new `requirements/site.css`, new `requirements/og/area-delivery.png` (the apart area now has a share picture), and local `out/reports/*` leftovers in the after tree (not CR content).
- `out/site/requirements.html` exists on both sides, meta refresh `0; url=requirements/`, canonical link, and now the home's og:/twitter: tags (checked in C5).

## C4 Format 2 manifest is refused (item 4) - proven

- `node --test out/test/site/requirementsSite/manifest.test.js`: 5 tests, 5 pass (`evidence/manifest-theme-tests.txt`).
- Direct call of `checkManifestFormat({manifest_format:"okfreq-report-manifest", format_version:2, requirements:{}})` throws: `okfreq report manifest: format 2 is not supported by this site (supported: 1).` A missing `format_version` and a manifest of another kind are refused too (test), and `readManifestIfPresent` does not take a refused manifest for a missing one.
- The out/test build is the one compiled from this head (worktree clean).

## C5 Browser behaviour (item 5) - proven

`node behave.mjs` on the built after site, Chromium 1259, 36 of 36 pass (`evidence/behave.txt`, `behave-report.json`):

- History (DELIV-010, 007): the retired row of GFM-012 exists, is hidden with History off, visible with it on, survives a reload either way; key stored as `okfreq-history` (was `req-history`).
- Search (DELIV-011, 017): opens by button and by `/`, Escape closes it; full ID `SwRS-MDOKFSTUDIO-DELIV-017` lists that behaviour first; short ID `deliv-17` lists the DELIV-017 pair first; bare `017` lists number-17 requirements of several areas before text hits; Enter follows the first hit.
- Play (DELIV-016): path 1 lights steps and shows the token; with `reducedMotion` nothing lights and no token shows.
- Cream diagram: use case diagram boxes compute to fill rgb(245, 241, 232), stroke rgb(214, 205, 189), text rgb(43, 42, 39) (the `--okfreq-bg`, `--okfreq-line`, `--okfreq-ink` of the site block; okfreq falls back from `--okfreq-diagram-*` to them).
- 800 and 390 px: no horizontal scroll on a use case, a behaviour, the delivery scope and the home; at 390 px the map is replaced by the list of states.
- Social tags (og:title, og:image, twitter:card) on the home, a scope, a use case, a behaviour and the delivery scope; each og:image resolves to a png; `requirements/og/areas-card.png` and `area-<scope>.png` for the 13 scopes exist; the redirect `requirements.html` carries the og tags and the refresh.
- Note (okfreq, same as before the CR): after Escape from the search field, focus stays on the hidden field, so `/` does nothing until focus leaves; the old viewer had the same `close()`. My script reloads between those steps. Not a regression.
- `node behave2.mjs` (`evidence/behave2.txt`), 5 of 5 pass, for scenarios whose marker was dropped: DELIV-009 S3 (a table scenario shows its table, no empty Given/When/Then), DELIV-008 S2 (3 paths, 2 shared states, "Where paths meet, they share the circle or the step"), DELIV-008 S3 (no Main paths: "not written yet", behaviours listed, no map), DELIV-010 S1 (retired SwRS has no page; its row says "superseded by" the replacement full ID). DELIV-014 S2 cannot be exercised: all 108 use case pages carry a diagram (`check:diagrams`: 108 checked).

## C6 Cream drift test (item 6) - proven

- `siteTheme.test.ts` "every setting of the requirements bodies equals its site token, its font or its scope colour" reads `OKFREQ_SETTINGS_CSS` (`--okfreq-*`), compares each value to the cream block of the extension's `PAGE_CHROME_CSS`, and asserts the page stylesheet carries the block. Tagged `@tests_req SwRS-MDOKFSTUDIO-DELIV-013#S4`.
- `node --test` of `siteTheme.test.js` and `manifest.test.js`: 13 tests, 13 pass. The built `out/site/requirements/site.css` holds the same block (`--okfreq-bg:#f5f1e8`, `--okfreq-paper:#fbf8f1`, `--okfreq-ink:#2b2a27`, `--okfreq-link:#a14e32`, the 12 area colours and the apart colour).

## C7 Markers of the 13 delivery SwRS (item 7) - proven, with the gaps listed

- `just requirements-update`: "0 indexes updated, 0 requirement OKF projections updated", `git status` clean.
- `just requirements-lint`: exit 0, "736 requirements, 0 errors, 43 warnings" (W2/W12 on existing text); `check:diagrams`: 108 StRS parse (`evidence/requirements-lint.log`).
- Scopes: `requirements/config.yml` carries the 13 scopes with the same title, description and order as the deleted `scopes.ts`, and `delivery` as apart (Python comparison against `git show origin/main:`, all equal).
- Wrapper file with `@implements_req`, per SwRS: 001 frame.ts; 007 write.ts; 008 theme.ts; 009 write.ts; 010 frame.ts; 011 write.ts; 012 cards.ts, frame.ts, write.ts, socialCard.ts; 013 buildSite.ts, siteTheme.ts; 014 theme.ts; 016 theme.ts; 017 frame.ts; 018 frame.ts; 036 manifest.ts.
- Tagged scenarios at the head (main in brackets when different): 001 S1 S3 S5 (S1 S3 S4 S5 S6 S7); 007 S1 S2; 008 S1 (S1-S4); 009 S1 S5 (S1 S3 S4 S5); 010 S2 (S1); 011 S1 (S1 S2); 012 S1-S6 (S1 S2 S3 S5 S6); 013 S1-S5; 014 S1 (S1-S3); 016 S1 S2; 017 S1-S5; 018 S1-S3 (S1 S2); 036 S1 (S1 S2). Tests: `requirementsSite/{chunks,frame,manifest,write,shareText}.test.ts`, `siteLayout.browser.test.ts`, `siteTheme.test.ts`, `siteLinks.test.ts`.
- Scenarios that lost their marker and are not among the six declared gaps (the new tests do not check them; the coder's round 1 note says they hold, okfreq's own output): 001 S4, S6, S7; 008 S2, S3; 009 S3, S4; 010 S1; 014 S2. I checked 008 S2, S3, 009 S3, 010 S1 by hand (C5). 001 S4/S6/S7 (n/a figures, missing trace file, chain rows) and 009 S4 stay untested; the home does show the chain with the three markers, "Paths tested" and "Paths accepted". Reported, not a failure: a marker must not claim a scenario no test checks, and the spec asks the coder to report, not to fix.
- The PR body draft has no per-SwRS result list ("scenario list above" has no list); the description is for the closing pass.
- Verification notes of eleven delivery SwRS still name deleted viewer tests (declared in the PR; text is out of scope).

## C8 Deleted files, no live reference (item 9) - proven

- `test/site/requirementsViewer/` held 33 files on origin/main: 31 deleted, 2 moved (`cards.ts` R061, `shareText.test.ts` R100) to `test/site/requirementsSite/`. The folder does not exist at the head.
- `git grep requirementsViewer HEAD`: only `requirements/id-mapping-2026-12.md`, `requirements/tiers/log.md` and the Verification notes of eleven delivery SwRS (history). None in `src`, `test`, `scripts`, `justfile`, `package.json`, `.github`, `tsconfig`. No `requirements-report-json`, no `req-history` outside history.

## C9 Before and after, 10 pages at 1280 px, Chromium, light (item 2) - proven

Method: `shoot.mjs` serves both `out/site` trees, `networkidle`, full page; `pixdiff.py` marks pixels differing by more than 16 levels. All 10 pages: 0 console errors, 0 failed requests, no horizontal scroll (scrollWidth = clientWidth), before and after. Footers show 4d98eed4 (before) and 651829ea (after).

| # | Page | Size before / after | Differing pixels |
|---|------|---------------------|------------------|
| 01 | requirements/ (home) | 1280x4666 / 4690 | 9.13 % |
| 02 | gfm/ (scope) | 1030 / 1001 | 6.37 % |
| 03 | delivery/ (apart scope) | 1479 / 1481 | 6.64 % |
| 04 | embed/StRS-...-EMBED-001/ | 4843 / 4819 | 4.51 % |
| 05 | gfm/StRS-...-GFM-001/ (use case with diagram) | 2716 / 2716 | 0.29 % |
| 06 | editing/StRS-...-EDIT-007/ (3 paths, shared states) | 3183 / 3183 | 0.30 % |
| 07 | markdown-extensions/StRS-...-MDEXT-001/ (no map) | 1497 / 1497 | 0.35 % |
| 08 | diagrams/SwRS-...-DIAG-001/ (table scenario) | 1592 / 1553 | 2.30 % |
| 09 | workspace/SwRS-...-WORK-056/ (exempt) | 999 / 999 | 0.25 % |
| 10 | preview/SwRS-...-PREVIEW-076/ (History on, replaces retired GFM-004) | 1178 / 1172 | 2.26 % |

Differences seen (all okfreq wording or drawing; the cream look, fonts, header, footer, cards and badges are the same):

- Home: chain diagram drawn differently; area descriptions wrap instead of being cut; delivery listed under "Other areas"; the real example card is now a plain `<pre>` block (the declared DELIV-001 S1 gap); figures captions reworded; "99.36% linked" -> "99.7% linked".
- Scope pages: an extra id chip; gfm "90% linked" -> "100% linked"; footer commit link in the link colour.
- Use case pages: wording of the Paths and map introductions; diagram boxes a little warmer; number of paths shown.
- Behaviour pages (08, 10): section counts no longer dimmed; Tested by rows lose the BUILD / UNIT / VISUAL kind tags; the Replaces row shows the retired file path as the link text where the old page said "Markdown file".
- Page 06 shared-state map: the last step's right label is cut at the card edge in both before and after (same clipping); rows sit about 20 px lower in after.

Look result (every image opened once, as an image): the images in `evidence/pages/` (01 to 10 before, after, diff, and `06-crop-map-right-before-over-after.png`) show page content and the footer commit link only. No username and no home folder path is visible in any of them. 0 image fails the look.

## Housekeeping

- No server or background task of mine is running (the scripts serve in the foreground and close on exit). Nothing started with `run_in_background` remains.
- Detached before worktree left at `C:\Users\gaeta\Projets\markdown-okf-schema-studio.worktrees\batch-15-CR-642-before` (detached at 4d98eed4, with node_modules and a Python environment).
- I changed no code and made no commit, push or rebase. The worktree is clean at the head.
- Wording: not judged (full normal pass).
