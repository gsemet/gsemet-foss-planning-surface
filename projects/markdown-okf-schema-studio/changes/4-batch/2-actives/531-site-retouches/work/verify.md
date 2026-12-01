# Verify CR-531 "Six site retouches"

Head: add0b037d023d832abdfdb4940dc1cac30ce20ef

Base: 0e7bcf5fd5207d50743015c209518304df32fa0a (origin/main). Every claim below was judged at add0b037 (`git rev-parse HEAD` in the CR worktree; `git status` clean). Raw outputs: `work/verifier/*.log` (home folder and user name replaced by `<home>` and `<user>`); images: `work/verifier/evidence/` with `before-after.md`. Never edited the CR worktree; the before is a detached worktree of the base (removed at the end).

## AC1, AC4, AC5: layout tests pass at the head, fail at the base

SHA add0b037. Command (CR worktree, after `npm run compile`, exit 0):

    STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs viewer-graph out/test/site/siteLayout.browser.test.js

Output (`head-siteLayout.log`): 7 tests, `pass 7`, `fail 0`, `skipped 0`: How we ship tables; comparison page; guard README Cream/Dark; guard requirements home area table; wide table at 420 px; Tested by margin (CORE-082 S5); ten cards in two rows of five (CORE-069 S5).

    node scripts/node-test.mjs unit out/test/site/siteTheme.test.js out/test/site/requirementsViewer/home.test.js out/test/site/howWeTest.test.js out/test/site/howWeShip.test.js

Output (`head-unit.log`): 33 tests, `pass 33`, `fail 0`, including "tables span their column, with left headers, and only short first-column labels do not wrap" (test 3), "home: the diagram shows where each marker sits", "home: the cards of paths..." (ten cards), "How we test has no Where column and names the simulated VS Code host", "What the release taught us opens with the release it follows".

Same tests at the base (detached worktree of 0e7bcf5f, `just dev` first, `base-dev.log`). The new tests cannot compile there as they are: `npx tsc -p . --noEmit` with the six test files copied in (`base-tsc-raw.log`):

    test/site/siteLayout.browser.test.ts(22,24): error TS2305: Module '"./buildSite"' has no exported member 'renderMarkdownBody'.
    test/site/siteTheme.test.ts(7,10): error TS2305: Module '"./buildSite"' has no exported member 'markTables'.

`renderMarkdownBody` and `markTables` are absent at the base. To run the tests anyway, a shim was appended in the base worktree only (not the CR worktree): `renderMarkdownBody` = the old pipeline with no table pass, `markTables` = identity. Then the browser test (`base-siteLayout.log`): `pass 2`, `fail 5`; the two passes are the two guards, the five non-guard cases fail with:

    How we ship ...: the Who does what table carries short-labels (actual false, expected true)
    comparison page ...: th text-align actual [ 'center' ], expected [ 'left' ]
    wide table at 420 px: TypeError getComputedStyle (no .table-scroll box exists)
    Tested by margin: the Tested by text starts where the Given text does: 49 against 63
    ten cards: actual 11, expected 10

and the unit run (`base-unit.log`): 33 tests, `pass 23`, `fail 10`: the 10 are the new or changed non-guard tests (4 of howWeShip, the howWeTest Where test, 3 of home, the changed siteTheme line-86 test and the new table test). The guards (link checks, test folders named, diagram title) pass at the base, as the specification says they should. Result: pass.

## AC2: How we ship

SHA add0b037. `git diff 0e7bcf5f -- docs/how-we-ship.md` has three hunks only: line 5 (intro "then follows one real release, 1.6.1, from the first merge to the Marketplace" becomes "then the steps of a release, from the last change to the Marketplace"); the section "Release 1.6.1, hour by hour" becomes "How a release ships" (lead, the figure `release-steps.svg`, two-item numbered list; the table of times, "In numbers" and the 1.6.1 paragraph removed); and the opening words of "What the release taught us": "The same afternoon, two remarks" becomes "After release 1.6.1, two remarks". Nothing else in the file changed. `git grep -n "release-1-6-1" HEAD` matches only `test/site/howWeShip.test.ts` (the assertions that it is gone); `git grep -n -i "hour by hour" HEAD -- docs` prints nothing. The figure and the list are in S2 (below). Test 5 passes (`head-unit.log`). Result: pass.

## AC3: How we test and the rename

SHA add0b037.

    git grep -n -i "simulated bench" HEAD -- . ':!requirements/tiers/log.md'

prints nothing (exit 1). `grep -n "Test level" docs/how-we-test.md` gives `47:| Test level | Command | CI job, when | Proves | Marker |`: no Where column. Test 4 passes. S3 shows the table without the column and the figure box "Simulated VS Code host". Result: pass.

## AC6: no regression

SHA add0b037. `git diff 0e7bcf5f..HEAD -- test/` (new files aside) read in full: the only removed assertions are `SITE_CSS.includes("table{display:block;max-width:100%;overflow-x:auto}")` of siteTheme.test.ts, replaced by `.table-scroll{max-width:100%;overflow-x:auto}` and by the new test 3; the `brokenLinks` helper of howWeTest.test.ts moved to `test/site/pageLinks.ts` (same code, imported by both tests); a message string of checkMarkers.test.ts reworded; the home test's SVG assertion only gained `@accepts_req`. No other assertion removed or weakened. `just check` (see AC9) passes every existing test. Result: pass.

## AC7: requirements

SHA add0b037.

    just requirements-lint            -> exit 0 ("main paths: 96 StRS checked, 625 SwRS citations, all valid"; "use case diagrams: 94 StRS checked, all parse")
    just requirements-update          -> exit 0 ("0 indexes updated", "0 requirement OKF projections updated"); `git status --short` empty after it
    git diff 0e7bcf5f -- requirements/tiers/strs/ | wc -c   -> 0

The W2 "Broken cross-link" warnings printed are for `SwRS-MDOKFSTUDIO-PALETTE-264.md`, a file this CR does not touch. `git diff 0e7bcf5f` of CORE-069, CORE-082, CORE-086 shows: CORE-069 statement and description add where each marker sits, new S7, S5 THEN adds "ten cards and none counts the known issues"; CORE-082 S5 adds the Tested by side margin; CORE-086 statement adds "every table SHALL span the width of its column with its headers aligned left, scrolling in its own box...", new S5 "A table of a page"; markers `@tests_req ...#S7`, `#S5` on the tests and `@implements_req SwRS-MDOKFSTUDIO-CORE-086` on `markTables`. `requirements/tiers/log.md` has the new entry "Site tables, release steps, the simulated VS Code host and where each marker sits (CR-531)" under 2026-12-01, with reason, the three requirements and "All three requirements are `proposed`". Result: pass.

## AC8: docs

SHA add0b037. `git diff 0e7bcf5f -- CHANGELOG.md` adds under `## Unreleased`: "On the published site, tables take the full width ... (CR-531 site, PR #563)". `just release-notes-check` exit 0: `release-notes: docs/releases-notes/2026-11-27-v1.13.0/release-notes.md ok`. Result: pass.

## AC9: gates

SHA add0b037.

    gh pr checks 563   (and gh pr view 563: headRefOid add0b037d023d832abdfdb4940dc1cac30ce20ef, draft, open)
    checks pass, report pass, static pass (5m19s), static-windows pass (11m57s), viewer-graph pass, visual pass, visual-2 pass; gallery, pages, tag-release, acceptance, integration, perf-547, release, release-check, stress, toc-loop skipping (heavy and release jobs, as on any PR)

    just check -> `EXIT 0` (`head-just-check.log`): unit run `tests 5604, pass 5597, fail 0, skipped 7` (the 7 skips are Windows-only watchdog and process-group tests, unrelated); `git status` clean after it.
    just ci-viewer-graph -> `ci-viewer-graph: passed`, `tests 25, pass 25, fail 0, skipped 0` (`head-ci-viewer-graph.log`), run with STUDIO_REQUIRE_CHROMIUM=1.

`just preflight` was not run here: the project's static stage on Windows is `ci-static`, which CI ran green at this head (`static`, `static-windows`), and `just check` passes locally; no long gate exists in chantier.yaml for this CR (the facts line lists none). Result: pass.

## Screenshots S1 to S9 (before at 0e7bcf5f, after at add0b037)

Commands: `just requirements-report`, `npm run site` in each worktree, then `shots.cjs` (Playwright Chromium on 127.0.0.1, 1128 px wide; S4a 420 px). Each image was opened; none shows the user name or the home folder. Per pair, against the criteria (details in `evidence/before-after.md`):

- S1: before, tables shrunk, centred headers, "Chief of / Staff", "Release / driver", "1. Pick and / grill" wrapped; after, tables span the column, headers left, these labels on one line (AC1 pass).
- S2: after shows "How a release ships": the figure with a Step 1 frame over boxes 1 and 2 ("Work with the Chief of Staff", "Release change request") and a Step 2 frame over boxes 3, 4 and 5 ("The owner approves", "CI releases", "The agent monitors"), who acts under each, the two-item list, no time or version; then "After release 1.6.1, two remarks of the owner" (AC2 pass).
- S3: after, five columns, no Where, "Simulated VS Code host" in the table and in the figure box, no overflow (AC3 pass).
- S4a/S4b: at 420 px the table is cut at its box edge and the page `scrollWidth` is 420 (= window); contributing's Architecture table is full width with left headers and folder cells on one line; its long cells wrap (AC1 pass).
- S5: after, the diagram has StRS to SwRS, Code (`@implements_req`) pointing at the SwRS, `@tests_req` under the SwRS pointing at the SwRS ("any level"), `@tests_req` under the StRS pointing at the StRS ("simulated VS Code host"), `@accepts_req` pointing at the StRS ("end to end in real VS Code"), dashed cross-cutting box to the SwRS, no arrow from the code to a test; the hint names the three markers (AC4 pass). Remark: the `@accepts_req` arrow runs up the left edge of the figure, readable but long.
- S6: before 11 cards (5, 5, 1) with "known issues in 71 SwRS"; after 10 cards, two rows of five, no known issues card (AC4 pass).
- S7: after, the "Tested by" heading, paths and UNIT tags keep a 14 px side margin, aligned with the GIVEN text; before they touched the card border (AC5 pass).
- S8: README Cream / Dark pictures intact in both (guard, pass). S9: comparison table full width, headers left, long first cells still wrap (AC1 pass).

## PR description

The body (read with `gh pr view 563`) matches the diff: Deliverables, Changes, Autonomous decisions (per-table no-wrap, `.table-scroll`, padding, two-item list, rename scope) and Known gaps agree with the code and tests above. Its "Impacts" section says "Before and after screenshots: to come from the verification at the pushed head": the Driver is to attach `work/verifier/evidence/` S1 to S9 (captured at base 0e7bcf5f and head add0b037). Not a failed claim.

VERIFIED
