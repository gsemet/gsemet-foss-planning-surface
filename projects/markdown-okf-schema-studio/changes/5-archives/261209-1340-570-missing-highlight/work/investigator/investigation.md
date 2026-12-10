# CR-570 investigation: highlight of every comment range

Worktree head: 970f3d09 (origin/main). Comment code is identical to v1.15.1 (the release of 2026-12-06);
`git diff v1.15.1 HEAD` on `src/core/render`, `src/page/modules`, `src/core/comments` and
`documentComments.ts` shows only style-file splits and a 2-line `commentCompose.ts` change. The owner's
screenshots (2026-12-09) therefore come from this code, or from v1.15.0 (differs in `commentMarkers.ts`
`markersOnly`/`imageAndMarkers`, `commentPlan.ts`, `mystRawHtml.ts`, `mystInlineTransforms.ts`).

## Result: the cause is NOT reproduced through the pipeline

Probe scripts (kept, rerunnable) are in `work/scratch/`: `probe.cjs`, `probe2.cjs`, `probe3.cjs`,
`probe4.cjs`. They need `npx tsc -p .` (writes only `out/`, ignored) and run from the worktree as
`node --import ./scripts/register-myst-patches.mjs <probe> [case]`. They use the real
`renderPreviewDocument` + `buildPage` + the page runtime in Chromium + `postedDocumentThreads`.

Every run below ends with the highlight present: `mark[data-okf-comment-thread]` holds exactly the
words between the markers, background `rgba(234, 92, 0, 0.33)`, 0 badges, 0 orphan entries, the 4 hidden
marker `span`s in the HTML, the heading text `D01. One daemon per user, thin clients around it`.

| Probe | What it did | Outcome |
| --- | --- | --- |
| probe `heading` | `### D01. <start>One daemon per user, thin clients around it<end>` + thread block, fresh load | highlight in the `h3` |
| probe `bold` | `**Rejected.** A <start>self-contained CLI<end> per call: ...` + thread block | highlight in the `p` |
| probe `real1` | both owner sources verbatim with front matter, the long `Why.` paragraph, the owner's thread bodies (author `az02065`, ids `t_d8ea1760`, `t_34822abe`) | both highlighted |
| probe `real1crlf` | same, CRLF line endings | both highlighted |
| probe2 `patchFirst` / `commentsFirst` | page of the text without markers, then the content patch (`planContentPatch`) of the text with markers, then `previewComments`, in both orders | both highlighted |
| probe3 | 12-section design document, 1600x900 window, scrolled 0/400/1000 | both highlighted, markers only inside the content root (no clone of the heading in a TOC or sticky band holds them) |
| probe4 | the whole creation flow: select words in the `h3` / the bold-lead `p`, Comment, Save, `planNewThread`, `applyTextEdits`, render | for the heading it writes exactly the owner's line `### D01. <!-- COMMENT:t_1:start -->One ...<!-- COMMENT:t_1:end -->`; highlighted |
| probe `heading` / `bold` + click | click the mark | popover opens (visible, thread text), Q2 holds as for a paragraph |

The two stages the spec doubted are fine: `convertThreadMarkers` keeps the marker `span`s in a heading
and after a `strong` (they are in the HTML), `between` and `walkRuns` in `commentPlan.ts` place them
(a marker after an element or after the number text of a heading is bridged correctly: `end()` is
called before an element, the marker bridges the text after it), the styles paint a `mark` in an `h3`
and in a `p` after `<strong>`. `postedDocumentThreads` posts both anchored (`orphaned:false`).
The dot after `D01` that looks missing in the screenshot is under the left border of the red box the
owner drew; the real render keeps it.

## What is left (unproven, in the order I would test)

1. **The live flow in the real VS Code window, not the page alone.** The host posts `previewComments`
   addressed to `(documentId, revision, requestId)` of the render (`rules.accepts` in
   `src/core/protocol/hostToPage.ts`: a `render` message with another revision or request ID is dropped
   silently). `post()` in `src/session/features/comments.ts` waits for the render (`documentText !==
   stage.sourceText` returns) and `tell()` does not repeat an identical posted list. The page fixes
   itself on `previewReady` (`preview.comments.posted = undefined`, `schedule(preview, 0)` in
   `rendering.ts` line ~610) and re-places the last threads after a patch (`commentThreads.apply()`),
   so I found no lost-message path on paper, but the probes send the messages by hand: the sequence
   (edit applied, render, patch, post, 150 ms debounce) was not run. A new thread created by the UI
   at 09:29 and 09:31 is exactly this flow. The harness for it is `test/integration/reviewComments.test.ts`
   (real VS Code, reads `preview.probe.lastComments`/`commentPosts`, `realWindowGaps.ts` `threadCounters`).
2. **The owner's real document or build.** Unknown: the Studio version on that Mac, whether paragraph
   threads in the same document highlight, what is above line 100 (the heading is at line 106, so there
   is front matter and sections I do not have), the theme (`--studio-editor-findMatchHighlightBackground`
   is the VS Code find-match colour: a theme where it is transparent shows no highlight anywhere, a
   document-wide symptom that would also hide paragraph highlights).
3. Document-wide effects of something above line 100 in the real file (an earlier thread whose range
   covers these two, a duplicate ID, a block under `[data-sphinx-preview-included]`): `claim()` gives an
   earlier thread its text first, and a thread with nothing left falls back to a badge, which is easy to
   miss. Not testable without the file.

## Files and entry points

- Render: `src/core/render/commentMarkers.ts` `convertThreadMarkers` (stage "comment thread markers" in
  `src/core/render/mystRenderer.ts` line 338).
- Page plan: `src/page/modules/commentPlan.ts` (`walkRuns`, `between`, `trimmed`); placement:
  `src/page/modules/commentPlacements.ts`; popover/press: `src/page/modules/commentThreads.ts`;
  styles: `src/core/preview/styles/reviewCommentStyles.ts` (`mark[data-okf-comment-thread]`, line 9).
- Host: `src/session/features/documentComments.ts` `postedDocumentThreads`,
  `src/session/features/comments.ts` `post`/`tell`, `src/core/comments/inFileThreads.ts` `readThreads`
  (`reasonOf`: a block not at top level is orphaned).
- Tests to extend: `test/page/commentInContainerInChromium.test.ts` (helpers `highlights`, `commentOn`,
  `selectIn`), `test/core/render/commentMarkers.test.ts` (S4 checks, line 174 heading ID),
  `test/integration/reviewComments.test.ts`. Requirement: `requirements/tiers/swrs/review-annotations/
  SwRS-MDOKFSTUDIO-REVIEW-227.md` (scenario S1 at line 53, verification notes).

## Smallest change

There is no code change I can name: the code under suspicion already does what the spec asks in
Chromium. If the owner's file or version shows nothing else, the smallest honest change is the tests
and the requirement rows of the spec (evidence 2, 3 and the REVIEW-227 S1 table): one Chromium test per
block type (heading, heading after a number, bold-lead paragraph, list item, table cell, quote), each
asserting the exact words and that pressing the mark opens the popover. List item, table cell and quote
are not yet probed here: the coder must run them first, because a failure there is the real bug the
general rule (Q1) is about.

## Risks

- Spec evidence 1 ("fails on `main` before the fix") cannot be met for the two sources of the goal: they
  pass on `main`. Do not invent a failing run; the notes must say so.
- Evidence 3 (HTML without the marker elements equals the HTML without markers, heading ID included) is
  already tested for a heading (`commentMarkers.test.ts` line 174); the new part is the bold-lead case
  and the exact `D01.` heading. No value other code measures from changes (no size or constant moves).
- The block types not probed (list item, table cell, quote, definition term, admonition line, link text)
  may carry the real cause; `MARKER_PHRASING_PARENTS` has `definitionTerm`/`link` but `listItem` and
  `blockquote` parents wrap their text in a `paragraph`, so they should work, to be shown.

## Questions only the user can answer

1. Which Studio version and platform produced the screenshots, and does a thread on a plain paragraph
   of the same document highlight? (If none highlights, the cause is document-wide or the theme.)
2. Can the owner give the document (or lines 1-140 of it) so the exact source is rendered? Until then
   the spec's evidence 1 has no failing case. If the owner prefers not to, the CR becomes the
   test-the-general-rule change above.
3. (Q2, already answered in the spec: same highlight and popover as a paragraph.) Verified: the popover
   opens on the heading and on the bold-lead mark; the open thread adds no distinct range style.

## Evidence plan

Kind of change: a rendering bug report that does not reproduce in the test environment; the deliverable
is tests, requirement rows and one screenshot, plus a real-window check of the live flow.

| What shows it | Before / after | Technique | Notes |
| --- | --- | --- | --- |
| New Chromium tests, one per block type, plus the two owner sources verbatim | the run output of `node scripts/node-test.mjs unit out/test/page/commentInContainerInChromium.test.js` (needs `npx tsc -p .`); passing on `main` for the two sources, failing runs only for a block type that really fails | the project's page test environment (`buildPage`, `launch`, `openPage`), `STUDIO_REQUIRE_CHROMIUM=1` to avoid a silent skip | state plainly that the two goal sources passed before any change |
| Live flow in real VS Code | a test in `test/integration/reviewComments.test.ts` (or `realWindowGaps.ts`): create a thread on heading words and on words after a bold lead through the real command, then read `preview.probe.lastComments` and the page marks | `npm run test:integration` / `just ci-integration` (real window; the screen must be unlocked) | the only path that would show a host-side loss; cannot run in the Chromium-only environment |
| Visual (spec evidence 4) | one screenshot of the preview with the `D01.` heading and the `**Rejected.**` paragraph highlighted, from `buildPage` + `page.screenshot` at 800x600 or via `just clip`-style capture | Playwright on the built page, then the PR; no username or home folder in the image (`buildPage` paths are in the temp folder, not in the picture) | a "before" screenshot would equal the "after" for the two sources: do not claim a fix with it |
| Requirements | `just requirements-lint`, `just requirements-update`, dated entry in `requirements/tiers/log.md`; `just check`; `just preflight` (Windows runs the static and security stages only) | the project's gates | S1 table rows in SwRS-MDOKFSTUDIO-REVIEW-227 |

Cannot be shown: a failing "before" for the owner's two sources on current code, and the owner's exact
environment (version, theme, the rest of the document) without the file. A failing run exists only if
the real-window test (item 2) or the owner's document finds one.
