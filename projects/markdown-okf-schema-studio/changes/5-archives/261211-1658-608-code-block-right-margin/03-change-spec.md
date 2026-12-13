# Change Specification: keep a right margin in code blocks

## Goal

In the user's words (2026-12-11): "code blocks need a small right margin". In a code block, a long
line runs into the right border, while the left side keeps its inset (screenshot
`intake/code-block-right-edge.png`: a dark, numbered block whose lines 7 and 13 touch or are cut by
the right border). After this change a code block keeps a small right margin, like its left one: no
character is drawn against the right border, whatever the block's horizontal scroll position and
whatever the width mode.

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

In Auto width mode, a top-level block wider than the column widens until its longest line fits
(`SwRS-MDOKFSTUDIO-LAYOUT-023` S8, `src/page/modules/widthMode.ts`: the needed width is the box
minus `clientWidth` plus `scrollWidth` of the `pre`), so its last character also ends against the
right border.

The left side is unaffected: the line starts 1em inside the border (the line numbers sit in that
inset plus `padding-inline-start` of the line).

## What changes

### Behaviour

1. **The margin.** Every code block keeps a right margin of 1em (the left inset of a plain block)
   between the visible text and the inner edge of its right border, in every width mode (Margin,
   Auto, Full width):
   - a block whose lines all fit between the two margins: unchanged (the existing 1em padding);
   - a block that scrolls horizontally, at scroll start and at any scroll position: the text is
     clipped 1em before the right border, not at the border;
   - the same block scrolled to its end: the last character of the longest line stops 1em before
     the right border;
   - **the new scrollbar**: a block whose longest line fits inside the block but ends within the
     right 1em (it fits today, with no scrollbar) now scrolls horizontally, with a scrollbar, so
     that its last character can stop 1em before the border; in Auto width mode a top-level block
     widens instead, while the available area has room (behaviour 5).
2. **Every code block.** The margin holds for every block the preview draws from fenced code or a
   MyST code directive: dark background on or off (`preview.codeBlocks.darkBackground`), numbered or
   not (`preview.codeBlocks.lineNumbers`, `:linenos:`), a diff block (`pre.myst-code-block-diff`,
   dark and light), a block with emphasized lines, a block with a file name (`.myst-code-filename`),
   a captioned block (`figure:has(> pre)`), a block nested in a list or an admonition.
3. **No wrapping.** Long lines still scroll; nothing wraps (`white-space: pre` on `pre > code` stays).
   The block's outer box (position, border, radius, background) does not change, and neither does
   its width outside Auto width mode.
4. **Nothing else moves.** The Copy code button (`[data-sphinx-preview-code-copy]`, placed by
   `installCodeCopy` in `src/page/modules/codeCopy.ts` from the block's box) keeps its place; the
   line numbers keep their place and their gutter; the left inset keeps its size. The horizontal
   scrollbar stays on the bottom border of the block, as today.
5. **What the scroll box does keeps working.** The `pre` stays the horizontal scroll box. The page
   never scrolls sideways (CODE-007 S3); a line exactly as wide as the room left between the two
   margins shows no scrollbar (CODE-007 S4, restated with the margin); in Auto width mode a
   top-level block that widens to fit its longest line is 1em wider than today, so that the line
   fits with its right margin, and scrolls only beyond the available area (LAYOUT-023 S8, restated);
   Auto width keeps the horizontal scroll offset of a code block when the width changes
   (LAYOUT-023, `scrolledBoxes`/`restoreScroll` in `src/page/modules/widthMode.ts`, which look for
   `table, pre`); a find match or a navigated range in a code block is brought into view sideways
   (TOOLBAR-010, `revealRangeInline` in `src/page/modules/revealInline.ts`, which walks up from the
   range to each box whose `overflow-x` scrolls); the comment marks and grips of a code passage stay
   on their text.

### Code

- `src/core/preview/styles/contentBlockStyles.ts` and, for the dark and diff refinements,
  `src/core/preview/styles/codeBlockStyles.ts` (`CODE_BLOCK_CSS`): the rules that give the margin.
  `pre` stays the scroll box (the scrollbar stays on the bottom border, `02-answers.md`): the margin
  comes from the content (an end-of-line spacer, so that the scrollable width ends 1em after the
  longest line) plus a cover of the right padding strip for the other scroll positions (for
  example a sticky element painted with the block's background). The details are the coder's
  choice within behaviours 1 to 5; the cover must not hide the line backgrounds of emphasized and
  diff lines in a way that reads as a cut, nor a comment mark. The marker
  `@implements_req SwRS-MDOKFSTUDIO-CODE-007` sits at the rule that gives the margin (in
  `CODE_BLOCK_CSS`, a comment above the export, or a named line in
  `src/core/preview/styles/contentBlockStyles.markers.ts` for a rule inside the
  `contentBlockStyles.ts` template string).
- `src/page/modules/widthMode.ts`: the Auto width need of a code block includes the right margin.
  If the end-of-line spacer is part of `scrollWidth`, the existing formula already does it and the
  code is unchanged; otherwise the need adds the margin. Either way the result is behaviour 5.
- No change to the renderer (`src/core/render/highlight.ts`, `mystNormalize.ts`): the markup of a
  block stays the same.

### Requirements (okfreq)

- `SwRS-MDOKFSTUDIO-CODE-007` ("Code blocks use one font scale, one box and scroll long lines",
  `requirements/tiers/swrs/code-blocks/`):
  - its normative text gains the margin ("… and keep a right margin of 1em between the text and
    the right border at every horizontal scroll position, the end of the scroll included, in every
    width mode");
  - a scenario S6 "A long line keeps a right margin" (GIVEN a block with a line wider than the
    block, WHEN it is shown at scroll start and scrolled to its end, THEN no character is drawn
    within 1em of the right border and the last character stops 1em before it), with a table whose
    rows are the block kinds of behaviour 2, each measured by evidence 2: dark numbered, light not
    numbered, dark diff, light diff, emphasized lines, file name, captioned, nested in a list,
    nested in an admonition;
  - S4 is restated: "exactly as wide as the block" becomes "exactly as wide as the room between the
    two margins";
  - the verification notes are corrected: the exact-fit line is proved by the real-Chromium test of
    evidence 3, not by `test/visual/scenarioDefinitions1.ts` (whose `syntax-narrow-python` scenario
    covers S3 only) nor by the stylesheet test of `test/core/preview/previewStyles.test.ts` (which
    reads the rules, not a layout); the new tests of evidence 2 and 3 are listed;
  - its `implemented_in_files` and `tested_in_files` follow the markers.
- `SwRS-MDOKFSTUDIO-LAYOUT-023` (`requirements/tiers/swrs/layout-width/`), scenario S8 "A code block
  fits its longest line": its table counts the right margin in the content a widened block must
  fit (the first row: "760 px of content, the 1em right margin included"), and the normative text
  says the code block widens "until its longest line fits with its right margin".
- Markers: `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6` at each test of evidence 1 and 2,
  `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S4` at the test of evidence 3,
  `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-023#S8` stays on `test/page/codeBlockBreakout.test.ts`.
- `just requirements-update` run, its generated files committed, and a dated entry in
  `requirements/tiers/log.md`.

### Changelog

A `fix` line under `## Unreleased` of `CHANGELOG.md`, in the form of the project's pull request
guideline ("CHANGELOG line"): a code block keeps a small right margin, in every width mode; a long
line no longer runs into the right border; a line that ends within that margin now scrolls with a
horizontal scrollbar (or, in Auto width, widens the block).

## Decisions (from `02-answers.md`)

- A small right margin on code blocks, in batch-14 (request of the user, 2026-12-11).
- The margin is visible whether or not the block scrolls horizontally, and also at the end of the
  scroll (behaviour 1).
- It applies to every code block: dark or light, numbered or not, diff, emphasized lines
  (behaviour 2), in every width mode, Auto included (behaviours 1 and 5).
- In VS Code and the web host (see "Host and default matrix").
- No wrapping of long lines (behaviour 3).
- The Copy button and the line numbers do not move (behaviour 4).
- Size "like its left one" (`01-intent.md`): 1em, the left inset of a plain block.
- "The web host" is the host of CR-596, which shares this stylesheet; nothing more to do for it
  here (Chief of Staff, 2026-12-11).
- The horizontal scrollbar stays on the bottom border of the block, as today (Chief of Staff,
  2026-12-11): `pre` stays the scroll box.
- The light diff block gets the right margin only; a left inset there is out of scope (Chief of
  Staff, 2026-12-11).

## Out of scope

- Wrapping long lines, a wrap setting, or any change to the line height or font.
- The left inset, the line number gutter, the block's border, radius and colours.
- Inline code (`:not(pre) > code`), the source panes of diagrams (Mermaid, PlantUML, Vega error
  details), the code cell output (`.myst-code-cell-output`) and the block source editor: they are
  not code blocks of behaviour 2.
- The placeholder of an unknown directive (`div.myst-unresolved.myst-directive` from
  `src/core/render/mystNormalize.ts`, whose `pre` wraps its source:
  `#sphinx-myst-preview-content .myst-directive pre { white-space: pre-wrap; }`): it is not a code
  block of behaviour 2.
- A left inset for a light diff block (today its lines start against their 3 px addition or
  deletion bar).
- The web host itself: it comes with CR-596 (queued), which takes `PREVIEW_THEME_CSS`; this CR
  depends on nothing in it and checks nothing there.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

## Host and default matrix

| Host | Default | Outcome |
| --- | --- | --- |
| VS Code preview (real preview page in Chromium, `test/page/`) | dark background on, line numbers on | margin at scroll start and end, Margin and Auto width |
| VS Code preview (real preview page in Chromium, `test/page/`) | dark background off, line numbers off | margin at scroll start and end, Margin and Auto width |
| VS Code preview (real preview page in Chromium, `test/page/`) | dark background on, diff block | margin at scroll start and end |
| VS Code preview (real preview page in Chromium, `test/page/`) | dark background off, diff block | margin at scroll start and end |
| HTML export (`src/core/export/htmlExport.ts`, same `PREVIEW_THEME_CSS`) | defaults | same stylesheet, so same margin; checked by the stylesheet unit test only |
| Web host (CR-596, queued) | defaults | dependency: CR-596 takes `PREVIEW_THEME_CSS` with the margin; no check in this CR |

## Evidence

Each check fails on the code before the change (constitution, section 3).

1. **Stylesheet unit test** (`test/core/preview/codeBlockStyles.test.ts` or
   `test/core/preview/previewStyles.test.ts`, `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6`): reads
   `PREVIEW_THEME_CSS` as shipped (the export of `src/core/preview/previewStyles.ts`, not a copy) and
   finds the rules that give the margin for a plain block, a diff block on the dark background and
   a light diff block.
2. **Geometry check in a real Chromium page** (a new `test/page/codeBlockRightMargin.test.ts`,
   built like `test/page/codeBlockBreakout.test.ts`: the real preview from the render pipeline,
   the shipped stylesheet, the page runtime built from `src/`, the pinned typewriter face of
   `test/page/pinnedFont.ts`; skipped with a message when no Chromium starts, unless
   `STUDIO_REQUIRE_CHROMIUM=1`; `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S6`). One page per cell of
   the matrix (dark background on and off, line numbers on and off), a 460 px pane in Margin
   width. The document holds one long block of each kind of the S6 table: plain, numbered (on the
   cell's setting), diff, emphasized lines (`:emphasize-lines:`), file name, captioned, nested in a
   list item, nested in an admonition; with the dark and light cells, the diff block covers the
   dark diff and light diff rows. For each block, at scroll start and after
   `scrollLeft = scrollWidth`:
   - the right edge of the visible text (the union of the client rects of a `Range` over the
     `code`, clipped to the visible part of the scroll box) is at least 1em minus 1 px before the
     inner edge of the right border;
   - at the end of the scroll, the last character of the longest line is 1em (± 1 px) before that
     edge;
   - `document.documentElement.scrollWidth <= window.innerWidth`;
   - nothing moves: outside Auto width the block's border box is as wide as its column; the Copy
     button over the hovered block keeps its 6 px inset (`inset` in `installCodeCopy`) from the
     block's top-right corner; at scroll start the first line number keeps its offset from the
     block's left border (1em in a plain block, as measured on the code before the change and
     written as a number in the assertion); the horizontal scrollbar sits on the bottom border
     (the `pre`'s `offsetHeight - clientHeight` is the scrollbar height plus the bottom border, as
     before the change);
   - no wrap: each `.myst-code-line` is one line box high (its height equals the computed
     `line-height` of the block, ± 1 px).
   A visual bench scenario (a new block in `test/visual/fixtures/67-code-block-comfort.md` at the
   `NARROW` width) gives the screenshot of the end-of-scroll state of the dark numbered block, which
   joins the PR.
3. **Exact fit** (CODE-007 S4, restated; a test in the same `test/page/codeBlockRightMargin.test.ts`,
   `@tests_req SwRS-MDOKFSTUDIO-CODE-007#S4`), in a real Chromium page: a block whose longest line is
   exactly as wide as the room between the two margins shows no horizontal scrollbar
   (`scrollWidth === clientWidth` of the `pre`) and the page has no overflow; the same block with a
   line one character longer, which ends within the right 1em, scrolls (`scrollWidth > clientWidth`)
   — the new scrollbar of behaviour 1.
4. **Auto width** (LAYOUT-023 S8, restated; `test/page/codeBlockBreakout.test.ts`,
   `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-023#S8` kept): in the "breakout" regime a widened block still
   shows no scrollbar and the last character of its longest line stops 1em (± 1 px) before the inner
   edge of its right border; the needed width the test computes from Margin includes the margin
   (the block is 1em wider than the same line needed before the change), and the "fits", "breakout"
   and "capped" regimes are judged on it. The PR says why each assertion changes (constitution,
   section 3).
5. **Existing checks kept green**: `syntax-narrow-python` (`test/visual/scenarioDefinitions1.ts`,
   `check_horizontal_access` reaches the far right), the code-block comfort scenarios
   (`test/visual/codeBlockComfortScenarios.ts`), the `overflow-x: auto` rule on `pre` in
   `test/core/preview/previewStyles.test.ts`, LAYOUT-023's Auto width scroll restore and
   TOOLBAR-010's reveal for a code block, the copy button tests
   (`test/page/modules/codeCopy.test.ts`), the code comment grips.
6. `just requirements-update`, `okfreq validate --check-links --project-root .` and
   `just preflight` pass.

## Open questions for the Chief of Staff

None.
