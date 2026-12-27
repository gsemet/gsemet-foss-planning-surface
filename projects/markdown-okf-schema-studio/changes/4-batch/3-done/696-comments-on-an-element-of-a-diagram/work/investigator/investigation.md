# CR-696 investigation (read only, at base 66a49491)
Smallest change: a `diagram` target kind in core (reader, finder, flowchart source lister) read through the existing thread block path; the host posts the found element's Mermaid name or `targetNotFound`; one new page overlay draws highlights after the content, plugged in beside the picture frames; CFM 0.2, skill, docs, requirements. No new dependency or page message.
Questions for the user: none (the spec has none).
Risks:
- R1 New Chromium tests are skipped in CI unless listed in `test:breakout`
- R2 Code assumes there are two target kinds
- R3 The CFM capture check takes a "not found" badge for a highlight
- R4 "Not found" has a page-side half the host cannot know
- R5 Files near the 800-line limit
- R6 Values tied to the example count, the version and the skill line limits
- R7 Geometry and drawing traps
- R8 CFM 0.2 adds a second capture pass to every site build

## Files and entry points, by "What changes" area

Core (`src/core/comments/`)
- New `diagramTarget.ts`: `DiagramTarget`, check, `findDiagramTarget`. Model: `codeTarget.ts` (`codeTargetAt`, `findCodeTarget`, its private `offsetOf`/`positionOf`, code-point columns) and `imageTarget.ts`.
- New `flowchartSource.ts`: the elements of one flowchart source. Must skip front matter and `%%{init}%%`.
- `inFileBlockRead.ts`: `ThreadBlock.target`, `readTarget` (new `diagram` branch beside image; code requires 4 attributes), `Rest.target`, `withTarget`.
- `inFileFormat.ts`: `serializeTarget` (156-166), header comment (8-20). `unescapeThreadAttribute` exists.
- `inFileSource.ts`: `Walk` and `walk()` (150-197; new diagram collection beside the code push at 179), `parseThreadSource` (345-379: collect diagrams only when a thread block holds a target), a new step beside `findTargets`, `findRetargetable` (313 skips only image). Fences and directives: `diagramKindOfFence` / `diagramKindOfDirective` in `core/render/diagramKinds.ts` (not a directive with a file argument or an empty one).
- `inFilePlacement.ts:624`: the "dropped markers" test treats any non-image thread as text or code; check it with a diagram thread.

Host and session
- `session/features/documentComments.ts`: `postedTarget` (76-86) needs a diagram branch, today anything but image is posted as code. `planCodeRetarget` (157-172): refuse a diagram target explicitly.
- `session/features/imageComments.ts`: `planImageRetarget` (192-223) refuses only `code`; refuse every non-image stored target.
- `src/core/protocol/commentMessages.ts:71`: `PostedCommentThread.target` type. Request validators (139, 164) and `src/core/protocol/pageToHost.ts` (386-409) already drop a diagram target: no change, test only.
- `session/features/comments.ts` (760): no change expected.

Page (`src/page/modules/`)
- New `diagramElements.ts` (geometry from the drawn SVG) plus an overlay module if one file would grow. Model: `imageOverlay.ts` (layer after content, `data-okf-comment-thread`, `aria-label`, smaller on top) with `overlayLayer`, `placeIn`, `drawnArea`, `inSight`, `watchPictures` from `imagePictures.ts`.
- `commentPlacements.ts`: create it beside `createImageOverlay` (91); update in `show`; add its boxes to `marks()`/`holders()`; handle the new place kind where placements are remembered (about 360, 420).
- `commentPlan.ts`: `ThreadPlace`, `ofTarget` (618) needs a `diagram` entry; `withCodes` (311) excludes only image targets; skip diagrams inside `[data-okf-sbs-card]`; `badge` for not found.
- `commentThreadData.ts`: new page type; `sanitize` (120) keeps only code or image today.
- `commentThreads.ts`: a highlight element that carries the thread attribute gets click, Enter/Space and popover through `holderOf`; add it to the `matches` list in `pressOutside` (about 684) so it behaves like a frame of another thread.
- `commentPopoverView.ts` (43-52): a third "Target not found" text; today not-image means code.
- `imageRetarget.ts`: `editable` (180) refuses only `code`; it casts to `ImageTarget` later.
- `codeRetarget.ts` `offer()` (186) keys on `thread.retarget`, which the host leaves unset once `findRetargetable` skips diagrams.
- `reviewCommentStyles.ts` (and the hidden-comments rules in `commentStyles.ts` 242-262).
- Redraw sources: `mermaidPreview.ts` (`showImage` replaces the children; theme observer; `studio:content-replaced`).

Review skill (`skills/review/`): `scripts/comment.py` `parse_target` (136), `parse_comments` target skip (~163), `describe_target` (243), `print_target` (271); `SKILL.md`.

CFM: new `docs/cfm/0.2/` (copy of 0.1 with `files/` and `_schema/`); new `test/core/render/cfm-spec-examples/0.2.json`; `test/site/cfmSource.ts` (`DIFFERENCES_HEADING` per version); `cfmCapture.ts` (`checkDisplayed`); `cfmSpec.browser.test.ts`. `cfmSpec.ts` and `cfmSpecExamples.test.ts` already loop over `cfmVersions()`.

Requirements and docs: new SwRS through okfreq; REVIEW-010, -027, -047, -057, -064, -075, -080, DELIV-013, -038, -040, the detail in REVIEW-053 and the step in StRS REVIEW-008; `requirements/tiers/log.md`; `docs/user/review-comments.md`; writing skill `references/examples.md`; `.agents/glossary/common.md` (lines 55-56 and a new "Diagram element"); `CHANGELOG.md` Unreleased; `package.json` + `test/build/test_workflows.py` (R1).

## Risks

R1. `npm run test:unit` picks up any `test/page/*.test.ts`, but those skip when Chromium cannot start, and the CI unit jobs install none. CI runs Chromium page tests only from the explicit list in `package.json` `test:breakout` (visual part 1, `STUDIO_REQUIRE_CHROMIUM=1`). Add the new files there and to `chromium_files` in `test/build/test_workflows.py` (~380); `test/build/visualScope.test.ts` reads the same list. The `visual` job has a 12-minute limit: keep the tests short.

R2. Places that read "not image = code" or "not code = image": `postedTarget`, `planImageRetarget`, `imageRetarget.editable`, the popover line, `withCodes`, `ofTarget`, `inFilePlacement.ts:624`, `findRetargetable`. Without the skip in `findRetargetable` a diagram thread gets `retarget: "content"` and `planCodeRetarget` would replace its target. C24 has to cover each.

R3. `cfmCapture.ts` `markOf` accepts `data-okf-comment-badge` as well as the highlight, so a "Target not found" picture of example 26 would pass C22. State `on` for that thread in `0.2.json` (the highlight element then has to be a matching tag, e.g. a `div`) or check the highlight element itself.

R4. The host finds elements in the source; a failed draw, or an element absent from the drawing, is known only to the page, and only after Mermaid has drawn (asynchronous, lazy by visibility). The badge, popover line and highlight need that page state; remembered placements (`commentPlanMemory.signatureOf`) do not include it. An overlay outside the content does not sit over an open block editor by itself: hide it there, as for pictures.

R5. Limit 800 lines in `src/` (`scripts/check-file-sizes.mjs`): `commentCompose.ts` 783 (17 left, no change expected), `commentThreads.ts` 776 (24), `comments.ts` 760 (40), `hostToPage.ts` 747, `inFilePlacement.ts` 639, `commentPlan.ts` 634, `reviewCommentStyles.ts` 609. New behaviour goes in new modules. Tests: limit 1500, `test_review_skill.py` 970.

R6. Example 26 inserted makes 64 examples: `#example-63` in `cfmSpec.browser.test.ts` (143-144) becomes 64; its `attempt(1|2|23)` calls keep their numbers. The "not defined" sentence of CFM keeps three items. `skills/review/SKILL.md` is at 160 of 160 lines (rewrite in place). The writing `SKILL.md` is 178 lines, which the test counts as 179 against 180: add none.

R7. The drawing is an `<img>` with an SVG data URL made from the trimmed source. Match elements by Mermaid name, never by source offset. The `viewBox` origin is not 0, the shown size is scaled (`MERMAID_DISPLAY_SCALE`, `:width:`), and `naturalWidth` is not the `viewBox` width. Reading geometry means laying the SVG out again: do it only for targeted diagrams (C16), keep it with the drawing, and remember that the SVG carries a `<style>` and ids that must not leak into the page. Mermaid 12.4 lays out with `elk` by default: verify `data-id` on what it really draws (C2).

R8. The site build (`cfmSpec.ts`) captures every example of every version, one after the other: 63 captures become 127. `viewer-graph` has a 15-minute limit and the browser tests a 15-minute build limit; not measured here. Watch the job time on the PR.

## Questions for the user
None.

## Evidence plan

Kind: feature with a visible change (highlight, badge, popover line, CFM pages) on top of parsing and writing rules. Before: on the base a `kind="diagram"` block does not read (`readTarget` returns nothing), so the thread is not valid; the Verifier shoots this on a detached worktree of the base. After: the same document at the pushed head, light and dark, kept in `work/verifier/evidence/` (project PR guideline). Fixture: one flowchart with a box, a labelled arrow and a subgraph without id, one thread each, in a neutral temporary folder.

| Id | Real flow that proves it |
| --- | --- |
| C1 | A whole Markdown document read by `readThreadSource` (LF and CRLF, `-->`, `</target>`, `&`, `"`, emoji; broken forms invalid): `test/core/comments/diagramTarget.test.ts` |
| C2 | Samples in the lister; then the same sources drawn by the real Mermaid bundle in Chromium (`openPreviewPage(..., "mermaid")` of `test/page/chartPage`, not `buildPage`, which loads only `preview.js`), the drawn names compared. Flowcharts in fixtures: 03, 06, 54, 70, 87, 97, 106 (two), `diagram-files/flow.mmd` as fence text; broken sources (40, 105) named as excluded. In `test:breakout` |
| C3 | Counted reads and listings on a hostile source doubled, 2 and 40 threads: new `flowchartSourceCost.test.ts`, on `inFileReadCost.test.ts` |
| C4 | One case per step and per not-found case of the 0.2 rule, through the document read, in `diagramTarget.test.ts` |
| C8 | Markdown text with thread blocks, read by the real session, shown by the real page and Mermaid (web host, as `test/host-web/studioInChromium.test.ts`): boxes measured against the drawn SVG (1.5 px), zooms and `:width:`, click and Tab+Enter in both modes, theme, edit, comments hidden, copy and export equal. Pictures compared by eye with prototype tab B. In `test:breakout` |
| C9 | `test/page/modules/` and `test/session/` for deleted element and missing diagram; failed draw and element absent from the drawing need Chromium (same file as C8) |
| C11 | Reply, Resolve, Reopen, marker repair and Delete messages sent to a session on an in-memory document; target bytes compared before and after |
| C12 | `test/build/test_review_skill.py` running `comment.py` as a subprocess (`list`, `--json`, `reply`) |
| C13 | `test/core/render/writingSkill.test.ts`, which already reads the skill files and `docs/user/review-comments.md` |
| C16 | Count of SVG layouts and geometry reads in Chromium on a page with no diagram target (0); existing REVIEW-043/044/051 tests |
| C18 | `just check`, then green PR CI at the same commit (on Windows `just preflight` runs only static and security) |
| C21 | `cfmSpecExamples.test.ts` for both versions; empty `git diff origin/main` of `docs/cfm/0.1` and `0.1.json`; diff of the two `index.md`; rule, SwRS and code read side by side |
| C22 | `cfmSpec.browser.test.ts` (job `viewer-graph`, runs on every PR); picture of example 26 opened and looked at, joined to the evidence (see R3) |
| C23 | `just requirements-lint`, `just check` markers, search for the old REVIEW-080 title, diff of StRS REVIEW-002 and -005 |
| C24 | Session test for refused code and picture retargets and dropped messages, document unchanged; page test with a code block and a picture between the markers, found and not found: no Set target, grip or frame |

What cannot be shown: a real VS Code window is not part of this plan (web host and Chromium stand for the webview).

## Environment on this machine
- The worktree has no `node_modules`, `out` or `.venv`: run `just dev` first.
- Headless Chromium 159 started here (checked with the main checkout's `playwright-core` 1.65.2; browser builds 1248 to 1260 are installed). The worktree locks 1.66.1; `just dev` installs its build. No repository test was run.
- To run a Chromium test locally: build first (`npm run compile`, `bundle`, `bundle:web-host`), and set `STUDIO_REQUIRE_CHROMIUM=1` so that a browser that does not start fails instead of skipping.
