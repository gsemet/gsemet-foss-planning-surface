# Change Specification: keep a right margin in code blocks

## Goal

In the user's words (2026-12-11): "code blocks need a small right margin". In a code block, a long
line runs into the right border, while the left side keeps its inset (screenshot
`intake/code-block-right-edge.png`: a dark, numbered block whose lines 7 and 13 touch or are cut by
the right border). After this change a code block keeps a small right margin, like its left one: no
character is drawn against the right border, whatever the block's horizontal scroll position.

## What happens today (measured)

The block is a `pre` with `padding: 0.9em 1em` and `overflow-x: auto`
(`#sphinx-myst-preview-content pre` in `src/core/preview/styles/contentBlockStyles.ts`). The right
padding shows only when every line fits. When a line is wider than the block:

- at scroll start, the line is clipped at the right border (a scroll box clips its content at its
  padding edge, not at its content edge), so the text runs into the border;
- at the end of the scroll, the last character stops against the border: the right padding is not
  part of the scrollable width. Measured in the Playwright Chromium of the project (Chrome 156): a
  300 px `pre` with 16 px side padding and a long line, scrolled to the end, leaves 0.1 px between
  the last character and the border, for a plain `code` and for line elements
  (`.myst-code-line`) alike.

The left side is unaffected: the line starts 1em inside the border (the line numbers sit in that
inset plus `padding-inline-start` of the line).

## What changes

### Behaviour

1. **The margin.** Every code block keeps a right margin of 1em (the left inset of a plain block)
   between the visible text and the inner edge of its right border:
   - a block whose lines all fit: unchanged (the existing 1em padding);
   - a block that scrolls horizontally, at scroll start and at any scroll position: the text is
     clipped 1em before the right border, not at the border;
   - the same block scrolled to its end: the last character of the longest line stops 1em before
     the right border.
2. **Every code block.** The margin holds for every block the preview draws from fenced code or a
   MyST code directive: dark background on or off (`preview.codeBlocks.darkBackground`), numbered or
   not (`preview.codeBlocks.lineNumbers`, `:linenos:`), a diff block (`pre.myst-code-block-diff`,
   dark and light), a block with emphasized lines, a block with a file name (`.myst-code-filename`),
   a captioned block (`figure:has(> pre)`), a block nested in a list or a directive.
3. **No wrapping.** Long lines still scroll; nothing wraps (`white-space: pre` on `pre > code` stays).
   The block's outer box (position, width, border, radius, background) does not change.
4. **Nothing else moves.** The Copy code button (`[data-sphinx-preview-code-copy]`, placed by
   `installCodeCopy` in `src/page/modules/codeCopy.ts` from the block's box) keeps its place; the
   line numbers keep their place and their gutter; the left inset keeps its size.
5. **What the scroll box does keeps working.** The page never scrolls sideways (CODE-007 S3); a line
   exactly as wide as the room left between the two margins shows no scrollbar (CODE-007 S4,
   restated with the margin); Auto width keeps the horizontal scroll offset of a code block when
   the width changes (LAYOUT-023, `scrolledBoxes`/`restoreScroll` in
   `src/page/modules/widthMode.ts`, which look for `table, pre`); a find match or a navigated range
   in a code block is brought into view sideways (TOOLBAR-010, `revealRangeInline` in
   `src/page/modules/revealInline.ts`, which walks up from the range to each box whose
   `overflow-x` scrolls); the comment marks and grips of a code passage stay on their text.

### Code

- `src/core/preview/styles/contentBlockStyles.ts` and, for the dark and diff refinements,
  `src/core/preview/styles/codeBlockStyles.ts` (`CODE_BLOCK_CSS`): the rules that give the margin.
  The implementation is the coder's choice, within behaviour 1 to 5. Two known ways, each with its
  cost:
  - the inner `pre > code` becomes the horizontal scroll box inside the padded `pre`: the clip edge
    then sits 1em inside the border at every scroll position and the end-of-scroll gap follows. The
    scroll box changes element, so the code and checks that name `pre` as the scroll box change with
    it: `scrolledBoxes` in `src/page/modules/widthMode.ts`, the candidate selector of
    `check_horizontal_access` in `test/visual/capture_final_checks.py` (`main pre, main table,
    main div`), the `overflow-x: auto` assertion on the `pre` rule in
    `test/core/preview/previewStyles.test.ts` (test "code blocks use one font scale, one box, and
    scroll a long line only when it does not fit"). Their intent stays (the long line scrolls inside
    its block); the PR says why each assertion changes (constitution, section 3). The horizontal
    scrollbar would then sit above the bottom padding, not on the bottom border: see the open
    questions.
  - `pre` stays the scroll box and the margin comes from the content (an end-of-line spacer for
    the end of the scroll) plus a cover of the right padding strip for the other scroll positions
    (for example a sticky element painted with the block's background). It must not hide the line
    backgrounds of emphasized and diff lines in a way that reads as a cut, nor a comment mark.
  The marker `@implements_req SwRS-MDOKFSTUDIO-CODE-007` sits at the rule that gives the margin (in
  `CODE_BLOCK_CSS`, a comment above the export, or a named line in
  `src/core/preview/styles/contentBlockStyles.markers.ts` for a rule inside the
  `contentBlockStyles.ts` template string).
- No change to the renderer (`src/core/render/highlight.ts`, `mystNormalize.ts`): the markup of a
  block stays the same.

### Requirements (okfreq)

- `SwRS-MDOKFSTUDIO-CODE-007` ("Code blocks use one font scale, one box and scroll long lines",
  `requirements/tiers/swrs/code-blocks/`) gains the margin in its normative text ("… and keep a
  right margin of 1em between the text and the right border at every horizontal scroll position,
  the end of the scroll included") and a scenario S6 "A long line keeps a right margin" (GIVEN a
  numbered dark block with a line wider than the block, WHEN it is shown at scroll start and
  scrolled to its end, THEN no character is drawn within 1em of the right border and the last
  character stops 1em before it), plus a table of the block kinds of behaviour 2. S4 is restated:
  "exactly as wide as the block" becomes "exactly as wide as the room between the two margins".
  Its `implemented_in_files` and `tested_in_files` follow the markers.
- Markers: `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6` at each test of the evidence below.
- `just requirements-update` run, its generated files committed, and a dated entry in
  `requirements/tiers/log.md`.

### Changelog

A `fix` line under `## Unreleased` of `CHANGELOG.md`, in the form of the project's pull request
guideline ("CHANGELOG line"): a code block keeps a small right margin; a long line no longer runs
into the right border.

## Decisions (from `02-answers.md`)

- A small right margin on code blocks, in batch-14 (request of the user, 2026-12-11).
- The margin is visible whether or not the block scrolls horizontally, and also at the end of the
  scroll (behaviour 1).
- It applies to every code block: dark or light, numbered or not, diff, emphasized lines
  (behaviour 2).
- In VS Code and the web host (see "Host and default matrix" and the open questions).
- No wrapping of long lines (behaviour 3).
- The Copy button and the line numbers do not move (behaviour 4).
- Size "like its left one" (`01-intent.md`): 1em, the left inset of a plain block.

## Out of scope

- Wrapping long lines, a wrap setting, or any change to the line height or font.
- The left inset, the line number gutter, the block's border, radius and colours.
- Inline code (`:not(pre) > code`), the source panes of diagrams (Mermaid, PlantUML, Vega error
  details), the code cell output (`.myst-code-cell-output`) and the block source editor: they are
  not code blocks of behaviour 2.
- A left inset for a light diff block (today its lines start against their 3 px addition or
  deletion bar): see the open questions.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

## Host and default matrix

| Host | Default | Outcome |
| --- | --- | --- |
| VS Code preview (simulated host, visual bench) | dark background on, line numbers on | margin at scroll start and end |
| VS Code preview (simulated host, visual bench) | dark background off, line numbers off | margin at scroll start and end |
| VS Code preview (simulated host, visual bench) | dark background on, diff block | margin at scroll start and end |
| VS Code preview (simulated host, visual bench) | dark background off, diff block | margin at scroll start and end |
| HTML export (`src/core/export/htmlExport.ts`, same `PREVIEW_THEME_CSS`) | defaults | same stylesheet, so same margin; checked by the stylesheet unit test only |

## Evidence

Each check fails on the code before the change (constitution, section 3).

1. **Stylesheet unit test** (`test/core/preview/codeBlockStyles.test.ts` or
   `test/core/preview/previewStyles.test.ts`, `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6`): reads
   `PREVIEW_THEME_CSS` as shipped (the export of `src/core/preview/previewStyles.ts`, not a copy) and
   finds the rules that give the margin for a plain block, a diff block on the dark background and
   a light diff block.
2. **Visual geometry check** in a real Chromium page of the visual bench
   (`@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6`): a fixture with long lines (a new block in
   `test/visual/fixtures/67-code-block-comfort.md`, or a new fixture) at the `NARROW` width
   (460 px), one scenario per row of the matrix above. For each long block, a content assertion
   measures, at scroll start and after `scrollLeft = scrollWidth`:
   - the right edge of the visible text (the union of the client rects of a `Range` over the
     `code`, clipped to the visible part of the scroll box) is at least 1em minus 1 px before the
     inner edge of the right border;
   - at the end of the scroll, the last character of the longest line is 1em (± 1 px) before that
     edge;
   - `document.documentElement.scrollWidth <= window.innerWidth`;
   - nothing moves: the block's border box is as wide as its column; the Copy button over the
     hovered block keeps its 6 px inset (`inset` in `installCodeCopy`) from the block's top-right
     corner; at scroll start the first line number keeps its offset from the block's left border
     (1em in a plain block, as measured on the code before the change and written as a number in
     the assertion);
   - no wrap: each `.myst-code-line` is one line box high (its height equals the computed
     `line-height` of the block, ± 1 px).
   The screenshot of the end-of-scroll state of the dark numbered block joins the PR.
3. **Exact fit** (CODE-007 S4, restated): a block whose longest line is exactly as wide as the room
   between the two margins shows no horizontal scrollbar (`scrollWidth === clientWidth` of the
   scroll box) and the page has no overflow.
4. **Existing checks kept green**, with any assertion that names the scroll box changed only in its
   target, intent kept and the reason given in the PR: `syntax-narrow-python`
   (`test/visual/scenarioDefinitions1.ts`, `check_horizontal_access` reaches the far right),
   the code-block comfort scenarios (`test/visual/codeBlockComfortScenarios.ts`), LAYOUT-023's
   Auto width scroll restore and TOOLBAR-010's reveal for a code block, the copy button tests
   (`test/page/modules/codeCopy.test.ts`), the code comment grips.
5. `just requirements-update`, `okfreq validate --check-links --project-root .` and
   `just preflight` pass.

## Open questions for the Chief of Staff

1. **"The web host"**: the repository has no web host (`src/` holds only the VS Code host and the
   in-memory host of the tests). Does it mean the HTML export (which shares the stylesheet, covered
   by the unit test of evidence 1), the browser pages of the visual bench, or nothing beyond VS
   Code?
2. **Scrollbar place**: if the inner `code` becomes the scroll box, the horizontal scrollbar sits
   above the block's bottom padding instead of on its bottom border. Is that acceptable, or must the
   scrollbar stay on the bottom border (which rules that way out)?
3. **Light diff block**: its lines have no left inset today (they start against their 3 px bar).
   It gets the 1em right margin like every block (behaviour 2); should it also get a 1em left inset
   so both sides match, or does that stay out of scope as written?
