# Highlight every comment range, in headings and bold-lead text too

## Goal

The owner writes review threads in the Markdown, and Studio shows each one as a highlight on the
text between its two markers. In two places of a real document the thread exists, but its text is
not highlighted in the rendered view (screenshots `image.png` and `image-1.png` in this folder):

1. a heading that starts with a number:
   `### D01. <!-- COMMENT:t_d8ea1760:start -->One daemon per user, thin clients around it<!-- COMMENT:t_d8ea1760:end -->`;
2. words inside a paragraph that opens with bold text:
   `**Rejected.** A <!-- COMMENT:t_34822abe:start -->self-contained CLI<!-- COMMENT:t_34822abe:end --> per call: ...`.

After this change, every anchored range is highlighted, whatever block holds it, and the open
thread shows its highlight on that range as it does elsewhere.

## Decisions (from `02-answers.md`)

- **Q1, scope: a general rule.** Every anchored comment range is highlighted in any block: heading,
  bold-lead paragraph, list item, table cell, quote. One test per block type. The fix is not limited
  to the two cases of the screenshots.
- **Q2, active highlight: yes.** The open thread shows its highlight on its range, as on a range of
  an ordinary paragraph (see question 2 at the end for what "active" covers).

## What changes

### 1. Reproduce and find the cause first

The cause is not known yet. The marker conversion (`convertThreadMarkers` in
`src/core/render/commentMarkers.ts`) treats `heading` and `strong` as phrasing parents, and the
plan of a thread of the document (`between` and `walkRuns` in `src/page/modules/commentPlan.ts`)
reads markers anywhere under `#sphinx-myst-preview-content`. So the expected path covers both cases
on paper; something on the way does not. Candidates, none confirmed:

- the render of the two sources (a stage that rebuilds a heading or the text after a `strong`, and
  drops or moves the hidden marker `span` elements, or the HTML sanitizer);
- the walk of `commentPlan.ts` (how `bridged`, `breaks` and the run index are kept when a marker
  follows an element such as `<strong>`, or sits after the number text of a heading);
- the host side (`postedDocumentThreads` in `src/session/features/documentComments.ts`,
  `src/core/comments/inFileThreads.ts`), if either thread is posted orphaned or with other lines;
- the styles (`src/core/preview/styles/reviewCommentStyles.ts`), if a `mark` is placed but not
  painted in a heading or after bold text.

The coder first renders the two sources above, each with its thread block, through the real
pipeline (`renderMyst` and the page in Chromium), and records in the round's notes where the
highlight is lost: no marker element in the HTML, no `mark[data-okf-comment-thread]` placed, a
badge or an orphan entry instead, or a `mark` with no visible background. The fix goes where the
cause is, not around it.

### 2. Fix

Make the cause found in step 1 place one highlight on the text between the two markers, for every
block type listed in Q1. The existing rules stay: white space at both ends is not highlighted
(SwRS-MDOKFSTUDIO-REVIEW-226 S1), a resolved thread shows the dotted underline, and the comments
toggle (SwRS-MDOKFSTUDIO-REVIEW-152) hides every highlight. The heading's rendered text and its ID
do not change (REVIEW-226 S4).

If the cause also holds in a block type not named in Q1 (a definition term, an admonition line, a
link text), the general rule of Q1 covers it: fix it in the same change and add its row.

### 3. Open thread on the range (Q2)

For each block type, pressing the highlight opens the thread popover, and the range shows the same
highlight colour and state while the thread is open as on a paragraph range.

### 4. Requirements

Per `requirements/guidelines/project.guidelines.md` ("During a change"):

- SwRS-MDOKFSTUDIO-REVIEW-227 S1 ("An anchored thread is highlighted between its markers") gains a
  table: one row per block type (paragraph, heading, heading that starts with a number such as
  `D01.`, paragraph that opens with bold text, list item, table cell, quote) with the outcome "the
  text between the markers is highlighted, and pressing it opens the thread". Its verification notes
  name the new tests.
- `@implements_req` markers follow the code that changes; `@tests_req SwRS-MDOKFSTUDIO-REVIEW-227#S1`
  on each new test.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

The writing skill `skills/writing-for-markdown-okf-schema-studio/` does not change: no rendered
syntax is added or changed.

## Out of scope

- Where a new comment writes its markers on a heading (the start marker written at the end of the
  previous line): that is CR `636-comment-on-a-title-captures-the-prev`. Here the markers are already
  inside the heading, written by hand or by an earlier version.
- Threads of a `.comments.json` file found by their quote (SwRS-MDOKFSTUDIO-REVIEW-017), unless the
  cause found in step 1 is shared with them; then say so in the round's notes.
- The known limits already written in SwRS-MDOKFSTUDIO-REVIEW-226 (markers inside an HTML `<table>`,
  code, math, diagrams): they stay as written.
- Any new visual style for the highlight.

## Evidence

1. **Regression of the owner's two cases.** A Chromium test in `test/page/` (beside
   `test/page/commentInContainerInChromium.test.ts`, with `buildPage` from `test/page/chromiumPage.ts`)
   renders the two sources of the goal verbatim, each with its thread block, and asserts that
   `mark[data-okf-comment-thread]` holds exactly `One daemon per user, thin clients around it`
   inside the `h3`, and exactly `self-contained CLI` inside the `p` after `Rejected.`, with no badge
   and no orphan entry. This test fails on `main` before the fix (the round's notes show the failing
   run).
2. **One test per block type (Q1).** In the same file, one test for each of: heading, heading after a
   number, bold-lead paragraph, list item, table cell, quote. Each renders a source with the markers
   around some words of that block, asserts the highlight holds exactly those words, then presses it
   and asserts the thread popover opens (Q2).
3. **Rendered page unchanged.** For the two sources of the goal, the HTML without the hidden marker
   elements equals the HTML of the same source without markers, heading ID included (the S4 check of
   SwRS-MDOKFSTUDIO-REVIEW-226, through `test/core/render/commentMarkers.test.ts`).
4. **Visual.** A screenshot of the preview with the heading and the bold-lead paragraph of the goal,
   highlights visible, in the PR (no username or home folder in the image).
5. `just requirements-lint`, `just check` and `just preflight` pass.

## Questions for the Chief of Staff

1. **The cause is unproven.** I could not render the two sources here: the main checkout's
   `node_modules` holds `markdown-it-myst` 1.0.19 where the patch reviews 1.1.0, and `just dev` is
   outside the spec-writer's rights. The spec makes the coder reproduce first (step 1). Fine, or do
   you want the cause found before the batch (an investigator pass)?
2. **What "active highlight" means (Q2).** The code has no separate style for the range of the
   thread whose popover is open: an unresolved thread is painted with the highlight colour, a
   resolved one with a dotted underline, and the open popover adds nothing to the range. The spec
   reads Q2 as "the same highlight and popover behaviour as on a paragraph". If the owner meant a
   distinct, stronger look for the range of the open thread, that is a new style for every range and
   should be asked.
