# Verify CR-634 CFM specification
Result: VERIFIED, one claim UNVERIFIED (evidence 8, the heavy `gallery` build), no failed claim.
Head: 854030fbc1194c6939e915103d09231225676f43 (claims carried from dea1a81: clean rebase onto b7f196e9, ids-check pass)
UNVERIFIED: evidence 8, `studio-site` artifact of the heavy `gallery` job: run 50035254654 at the head ended failure; `gallery`, `pages` skipped (their `report` needs the failed jobs); `integration (1)` ("the echo of our own write is skipped") and `acceptance (trust-security)` (net connect timeout, 0 s) failed, both VS Code jobs on code this CR does not touch (no `src/` or `test/integration` change). The site was built locally instead (claims 1-4).
open: evidence 8 only (needs a green heavy run; not the CR's failure). Not judged: the PR description (not given).
Wording: 0, no description given.

All claims judged at dea1a81f22f0118e5374d5f8a6567093291409f6. Worktree left clean (`git status` empty).

## C0 CI at the head
- `gh pr checks 731` (run 50035222578, head `dea1a81f`, draft, base main): static, static-windows, security, embed, viewer-graph (3m3s, limit 15), visual, visual-2, visual-3, visual-4, visual-scope, report, checks: pass; gallery, pages, release: skipping.
- Heavy dispatch 50035254654, headSha dea1a81f: success for embed, static, static-windows, security, perf, viewer-graph, integration (2), (3), stress (1), (2), visual 1-4; failure for the two jobs above, then `report`, `checks`. Main push runs (235de97, 8840e0a) were green, so the two failures are unproven flakes, not shown tied to the CR (diff holds no `src/`, no VS Code test).

## C1 Built site (spec evidence 1, 5)
`just site-assemble` stops at its step `site:gallery`: "Cannot curate E2E gallery: the final review report is missing" (needs a heavy run's reports, known and stated in the PR body); its bundle steps ran. `npm run site` then ran: `Built static site at ...\out\site`, exit 0, 1m08s (log `work/scratch/npm-site.log`).
- `out/site/cfm/{index.html,index.md}`, `out/site/cfm/0.1/{index.html,index.md}` exist; `cmp` of both twins with `docs/cfm/0.1/index.md`: equal; sha256 of all three `0ad53ac3...d9c`.
- `files/` and `_schema/note.schema.yaml` copied beside both; `cfm/0.1/captures/` holds 63 pictures; the page holds 63 `Example` headings and 63 captures; source holds 63 examples.
- `<link rel="alternate" type="text/markdown" href="index.md">` in both pages; visible line "This page as Markdown: index.md".
- Buttons: `Copy raw text` (`#cfm-copy`) and `<a id="cfm-download" href="index.md" download="cfm-0.1.md">Download .md</a>` in both pages.
- Header of `cfm/index.html`: Home, Contributing, How we ship, How we test, CFM (`./`), Gallery, Videos, Performance, Requirements: nine, in order.
- Social card tags in both pages: og/twitter title "Collaborative Flavored Markdown (CFM)", the stated description, `og:image` `.../og/cfm.png`, 1200x630, alt text, `og:url` of the page's own address. `out/site/og/cfm.png` 71 718 bytes; `site-manifest.json` lists `cfm/index.html`, `cfm/0.1/index.html`, `og/cfm.png`.
- No `gaeta`, `C:\Users` or `/Users/` in `out/site/cfm` or `out/site/og` (grep: no file).

## C2 Example test (evidence 2)
`node scripts/node-test.mjs unit out/test/core/render/cfmSpecExamples.test.js` (the repo's runner, with the MyST patches): 65 pass, 0 fail (63 examples plus the coverage tests). Run in this worktree; run bare with `node --test` it fails on a missing `markdown-it/lib/common/utils.js`, the patches import, not a defect.
Failure demonstrations in a scratch copy under `work/scratch/demo` (removed after; worktree untouched), each undone (`cmp` with the backup, then 65 pass again):
- expected result of example 2 changed ("Centred" -> "Centered"): `✖ 0.1: example 2 gives its stated result`.
- example 64 added to the source without a stated result: `✖ 0.1: every example has a stated result and every stated result has an example`; pass 64, fail 1.
- source of example 5 altered (summary "More" -> "Less"): `✖ 0.1: example 5 gives its stated result`.

## C3 Twin, header demonstrations (evidence 1-3 of this brief)
- Twin: in the scratch copy the compiled `out/test/site/cfmSpec.js` wrote `source + "x"` for the twin; `cfmSpec.browser.test.js` (Chromium, `STUDIO_REQUIRE_CHROMIUM=1`): `✖ a tool author reads an example beside its rendering...` with `AssertionError: cfm/index.md is the source`; undone, the same run passes 4 of 4 (`work/verifier/browser-base.log`, `browser-twin.log`).
- Header: the compiled `siteHeader.js` without its CFM line; `siteTheme.test.js`: `✖ a main page and a viewer page carry the same brand and the nine links` with actual 8 names, expected 9 (including CFM); undone; in the real worktree `siteTheme` and `siteLinks` tests: 15 pass, 0 fail. (A second red in the scratch copy, "the stylesheet keeps wide content", is from the scratch lacking the stylesheet source, absent in the worktree run.)
- Bundles missing while Chromium is required (first scratch run, `out/embed` not copied): `Error: out/embed/host/ is not built: run npm run bundle and npm run bundle:web-host`, three tests red (`work/verifier/browser1.log`).

## C4 Requirements (evidence 5, wording)
- `just requirements-ids-check origin/main`: `check-requirement-ids: passed (5 ids added, 78 refs compared)`.
- `just requirements-lint`: exit 0; `requirement wording: 725 requirements checked, 2 warnings ... 0 exceptions applied`: the two warnings are EDIT-139 and EDIT-140 (title length), files this CR does not touch (diff of `requirements/` lists only delivery files, guidelines, log).
- SwRS DELIV-038..041 exist (A in the diff; origin/main holds 035..037; 035..037 are still in the tree from main). Markers: 038 `@tests_req #S1..S3` in `cfmSpecExamples.test.ts`, `@implements_req` in `cfmSource.ts`; 039 in `cfmSpec.ts`, `cfmSpec.browser.test.ts`; 040 in `cfmCapture.ts`, browser test; 041 in `cfmSpec.ts`, browser test; `@accepts_req StRS-MDOKFSTUDIO-DELIV-004#S1` on the browser test; `check-marker-companions.mjs` names DELIV-004. DELIV-013 changed (nine links).
- `.vscodeignore` line 53: `docs/cfm/**`.

## C5 Screenshots (evidence 7), in `evidence/` of the CR folder
Taken from the built site served on 127.0.0.1 with the repo's Playwright; images loaded (lazy images forced), no sideways scroll (scrollWidth equals innerWidth: 1280/1280 wide, 390/390 narrow, every shot).
Look (floor 8) on each, opened once: no user name, no home folder; page text carries only Ada, Bob, example.com. All pass.
- `cfm-top-wide.png`, `cfm-0.1-top-wide.png`, `cfm-top-narrow.png`: title, version, twin line, two buttons, nine-link header; example 1 beside its capture (wide), stacked (narrow).
- `cfm-example-9-gfm-difference-wide.png` (differences from GFM, 9 to 14 with captures), `cfm-example-1-text-thread-wide.png` and `-narrow.png`, `cfm-example-21-code-passage-wide.png` and `-narrow.png` (code passage "Ada" highlighted after the emoji, thread open), `cfm-example-24-image-frames-wide.png` (frame on the red circle, thread open), `cfm-example-35-extensions-colour-wide.png`, `cfm-example-43-myst-admonition-wide.png`, `cfm-example-55-diagram-mermaid-wide.png` (Mermaid, PlantUML, Vega-Lite drawn), `cfm-example-62-properties-wide.png` (properties tables, schema example, licence notice).
- `cfm-social-1200x630.png`: copy of `out/site/og/cfm.png`: title, Markdown on the left, rendering with highlight and open thread on the right, brand footer; large type; passes. A phone-size version of the card was not made separately (evidence 7 asks for it): UNVERIFIED as a separate image; the 1200x630 picture is readable at reduced size on sight.
Observations, not failures: example 37's sentence reads "a panel titled “” holds the sentence" (an empty title in quotes); the page footer says "Generated from the repository README and current local reports." which is the site's footer text, not about CFM. Example 20 (thread on a whole code block, orphaned) is a stated deviation, accepted as told.

## Background tasks
The scratch browser test run I started in the background was stopped with TaskStop (confirmed stopped); nothing else left running. The scratch folder `work/scratch/demo` was removed (its `node_modules` junction removed first; the worktree's `node_modules` still present).

## verdict
VERIFIED at dea1a81f22f0118e5374d5f8a6567093291409f6, with evidence 8 and a separate phone-size card picture left UNVERIFIED as written above.
