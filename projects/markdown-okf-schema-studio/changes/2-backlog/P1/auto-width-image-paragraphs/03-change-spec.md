# Auto width widens a linked image and a paragraph of several images

Short name: `auto-width-images`. Product revision read: `970f3d09` (main).

## Goal, in the owner's terms

In the width mode **Auto**, an image wider than the text column breaks out of it, up to the
available area (SwRS-MDOKFSTUDIO-LAYOUT-023). Two kinds of top-level image paragraphs miss that
today:

1. a **linked image** alone in a paragraph (`[![Diagram](wide.png)](https://example.org)`) stays
   capped at the column, while the same image without the link breaks out;
2. a paragraph holding **several images and no text** is measured once, from its first image: a
   wide image after a narrow first one stays capped at the column, and a paragraph whose images
   are all linked is never measured.

After this change both widen like a lone image does. The owner chose the layout of a paragraph of
several images: it widens to its **widest image**, within the limits LAYOUT-023 already sets for a
single image, and each image keeps its own aspect ratio.

CR-511 recorded both cases as a Known issue of LAYOUT-023 and left the code as it was; this CR
fixes the code and removes that Known issue.

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A top-level paragraph of several images and no text widens to its widest image: the largest of the sizes of all its images is measured, within the limits LAYOUT-023 already sets for a single image (relative sizes, author pixel width, 1 px tolerance, cap at the available area, centring); each image keeps its own ratio. | §1, §2, §4 |
| Q1 (rider) | A linked image alone in a top-level paragraph widens like an unlinked one. | §1, §4 |
| Destination | Running batch batch-13. | — |
| Spec critic | No (a layout fix covered by tests; the owner may flip it). | — |

## Today, in the code

`src/page/modules/widthMode.ts` (449 lines), function `createWidthMode`:

- `wrapperOf(element, content)` accepts an `img` only when its **parent** is a `p` that is a
  direct child of the content and holds no text. In `<p><a href><img></a></p>` the parent of the
  `img` is the `a`: no wrapper, so a linked image is never measured.
- `sizedElement(wrapper)` returns `wrapper.querySelector("img")`, the **first** image of the
  paragraph. `eligibleWrappers` reads the relative size (`%`, `em`, `rem`) from that first image
  only, and `measureWide` reads the declared width (`data-okf-width` or `width`) and the intrinsic
  width (`naturalWidth`) from that first image only. A paragraph with a direct `img` child is found
  through that child; one whose images are all inside links is not found at all.
- `measureWide` also sets the figure mark `data-sphinx-preview-figure` (SwRS-MDOKFSTUDIO-LAYOUT-022)
  on a paragraph whose only shown child is an `img`; that mark centres the image and is a separate
  rule (see "Out of scope").
- The verdict cache `src/page/modules/widthVerdicts.ts` (`boxesOf`) already reads the sizes of
  **every** `img` of a wrapper: a wrapper is measured again when any of its images finishes loading
  or changes size. It needs no change.
- The `MutationObserver` at the end of `createWidthMode` (`canBreakOut`) already treats a top-level
  `p` holding any `img` (nested or not) as a block that can break out. It needs no change.

## What changes

### 1. Which paragraphs are measured (`wrapperOf`)

An **image paragraph** is a `p` that is a direct child of the content, whose text content is empty
once trimmed (as today), and that holds at least one image placed in one of these two ways:

- the `img` is a direct child of the `p` (today's case);
- the `img` is the only shown child of an `a` that is a direct child of the `p` (a linked image).
  "Shown" excludes the hidden comment marker elements (`MARKER_ELEMENTS` of
  `src/page/modules/commentPlan.ts`), the same filter the figure mark already applies.

`wrapperOf` returns that paragraph for either kind of image, so a paragraph is found whether its
images are bare, linked or mixed, and whatever the position of its widest image. An image nested
any deeper, or inside another element (`span`, `picture`, `figure`…), is not an image of the
paragraph for this rule (see "Out of scope" and open question 1). A paragraph in a list item,
admonition, block quote, tab set, dropdown or card is still never measured (S9 unchanged).

### 2. How an image paragraph is measured (`sizedElement`, `eligibleWrappers`, `measureWide`)

For an image paragraph, each of its images (in the sense of §1) is sized as a lone image is today:

- an image sized relative to the column (`data-okf-width` ending in `%`, `em` or `rem`) asks for no
  width of its own: it adds nothing to the paragraph's need;
- an image with a pixel `data-okf-width` counts that width and not its intrinsic width (S5);
- an image without `data-okf-width` counts the largest of its `width` attribute and its
  `naturalWidth`;
- an image that is not displayed (computed `display: none`, such as the theme variant of
  `htmlBlockStyles.ts` that the current theme hides: `img.okf-theme-dark` in a light theme) adds
  nothing: the paragraph widens to the widest image the reader sees.

The paragraph's need is the largest of these image widths, and, as for every wrapper today, of its
`scrollWidth` and its box width; it is rounded up, then capped and marked by the existing rules of
`measureWide` unchanged: breakout = need − column, capped at the available area (pane − TOC reserve
− 2 × 16 px gutters), no mark for a gain of 1 px or less, centring shift as today.

`eligibleWrappers` skips an image paragraph only when **every** one of its images is sized relative
to the column (for a paragraph of one image: exactly today's rule). The skip for an open source
editor or a non-cell `textarea` is unchanged.

The SVG path of `sizedElement` (a `.myst-svg-figure` declares its size on its `svg`) and every
other wrapper (table, figure, `pre`, Mermaid and diagram wrappers, a top-level `img`) keep today's
behaviour exactly. The implementation keeps one sizing function for a single image and applies it
to each image of a paragraph; `widthMode.ts` stays under the 800-line ratchet (constitution §2).

### 3. What the reader sees

No CSS change. The wide paragraph gets `data-sphinx-preview-wide`, `--sphinx-preview-breakout` and
`--sphinx-preview-breakout-shift` as a lone image does (`contentLayoutStyles.ts`, the Auto rule on
`#sphinx-myst-preview-content > [data-sphinx-preview-wide]`); its images keep the shipped image
rules, so each one is at most as wide as the paragraph and keeps its own aspect ratio. Images that
do not fit side by side in the widened paragraph wrap to the next line as they do in the column
today. A paragraph of several images keeps no figure mark (LAYOUT-022 S5 unchanged), so its images
stay aligned as today.

### 4. Requirements (`requirements/`)

`SwRS-MDOKFSTUDIO-LAYOUT-023` (`requirements/tiers/swrs/layout-width/`):

- **Normative text**: "(a direct child of the page content, or an image alone in a top-level
  paragraph)" becomes "(a direct child of the page content, or a top-level paragraph that holds no
  text and only images, each one bare or alone in a link, widened to its widest image)". Same in
  the `description` front matter.
- **New scenario S10 (nominal): Image paragraphs**, a table, with Auto, a 700 px column and a
  1000 px pane:

  | Input | Outcome |
  | --- | --- |
  | A paragraph holding only a linked image of intrinsic width 900 px | The paragraph is marked wide with a breakout of 200 px |
  | A paragraph holding a 400 px image then a 900 px image, no text | Marked wide with a breakout of 200 px (the widest image, not the first) |
  | A paragraph holding two linked images, 400 px and 900 px | Marked wide with a breakout of 200 px |
  | A paragraph holding an image with `data-okf-width` 50% and a 900 px image | Breakout of 200 px: the relative image adds nothing |
  | A paragraph holding two images with `data-okf-width` 50% and 20em | Not marked wide |
  | A paragraph holding a 600 px image and an image with `data-okf-width` 800 and intrinsic width 3000 px | Breakout of 100 px (the author's 800 px) |
  | A paragraph holding a 400 px image and a 3000 px image | Capped at the available area: breakout 268 px |
  | A paragraph holding a 400 px image and a 701 px image | Not marked wide (a gain of 1 px) |
  | A paragraph holding a shown 400 px image and a hidden (`display: none`) 3000 px theme variant | Not marked wide |
  | A paragraph holding a 900 px image inside a `span` | Not marked wide (only a bare or linked image counts) |
  | Several images in the widened paragraph, in a real browser | Each image keeps its aspect ratio (rendered height / width equals natural height / width within 1 px) and none is wider than the paragraph |

- **Known issues**: the first item ("A linked image alone in a top-level paragraph is not
  widened. A top-level paragraph holding no text and several images…") is removed.
- **Verification notes**, Criteria: "a paragraph only when it holds no text and an image is its
  direct child (once, with the declared, intrinsic and relative sizes of its first image, linked or
  not; see Known issues)" becomes "a paragraph only when it holds no text and its images are each
  a direct child or alone in a direct-child link, measured from the largest size of its shown
  images, a relative-sized image adding nothing, and skipped only when every image is
  relative-sized". A Method line names the new tests of §5.
- S9 gains one row: "Auto, a wide linked image alone in a paragraph inside a block quote | Neither
  the image, the link, the paragraph nor the block quote is marked wide".
- `@implements_req SwRS-MDOKFSTUDIO-LAYOUT-023` stays at `wrapperOf`, the sizing function and
  `measureWide`; each new test carries `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-023#S10` (or `#S9` for
  the nested row).
- `just requirements-update` run and its generated files committed; a dated entry in
  `requirements/tiers/log.md`.

No StRS changes (StRS-MDOKFSTUDIO-LAYOUT-003 already asks for wide elements to break out).
LAYOUT-022 (figure mark) is not changed.

### 5. Tests

- `test/page/widthModeScenarios.test.ts` (runtime harness, `autoFixture`): one test per S10 row
  except the last, built with `paragraphOf` and `image` (a linked image as an `a` element holding
  the `img`). The assertions read `data-sphinx-preview-wide` and `--sphinx-preview-breakout` on the
  paragraph. The existing test "an image sized in %, em or rem…" and LAYOUT-022's "a paragraph with
  … two images, is not a figure" keep passing unchanged.
- `test/page/runtimePageControls.test.ts`, the test `T10b: a wide block nested in a container is
  not measured`: a linked image alone in a paragraph inside a container is added (S9 row).
- A real-browser test on the rendered page and the shipped stylesheet, in the style of
  `test/page/codeBlockBreakout.test.ts` (new file `test/page/imageParagraphBreakout.test.ts`, or
  a case in `test/page/widthVerdictsInChromium.test.ts` if it fits there): a Markdown page with a
  linked wide image, a paragraph of a narrow then a wide image, and a paragraph of two linked
  images, rendered from Markdown (`[![a](…)](…)`), images as data URIs of known sizes, in Auto at
  a known pane width: each paragraph's box width is column + breakout, the breakout is the one of
  the S10 table, and each image keeps its aspect ratio and is no wider than its paragraph (last S10
  row). The same page in Margin: no paragraph is marked wide.
- The verdict cache: a case in `test/page/widthVerdictsInChromium.test.ts` where the **second**
  image of an image paragraph finishes loading (or its `src` changes to a wider one) measures the
  paragraph again and widens it (S6 "an image that finished loading", now for any image of the
  paragraph).

## Out of scope

- The figure mark `data-sphinx-preview-figure` (LAYOUT-022): which paragraph is centred as a
  figure does not change. A linked image alone keeps no figure mark, a paragraph of several images
  keeps none (LAYOUT-022 S5). See open question 2.
- An image inside an element other than a link (`span`, `picture`, `figure`, a nested link), and a
  paragraph that holds text beside its images: not measured, as today.
- Margin and Full width modes, tables, code blocks, Mermaid and diagram wrappers, top-level `img`
  and `figure` elements: unchanged.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax is added
  or changed (only the width of an existing one), so no update is required; `references/svg.md`
  ("break out like an image") stays true.
- A new visual scenario (`test/visual/`): not required; the real-browser test of §5 checks the
  layout.

## Evidence that proves it

1. The unit tests of `test/page/widthModeScenarios.test.ts` and
   `test/page/runtimePageControls.test.ts` (the unit step of `just check`): the S10 and S9 tests
   pass at the head under test, and they fail on `970f3d09` for the linked image, the
   wide-second-image and the two-linked-images rows (run once against the base, output quoted in the
   PR's Tests section).
2. The real-browser test of §5 passes at the head under test on the shipped stylesheet and
   renderer of that head, loaded as `test/page/codeBlockBreakout.test.ts` loads them, not a copy.
3. `uv run --no-sync --group requirements okfreq validate --check-links --project-root .` and the
   coverage check pass; LAYOUT-023 has S10, no first Known issue, and `@tests_req …#S10` markers in
   the test files listed in its `tested_in_files`.
4. `just check` and `just preflight` pass (on Windows, its static and security stages; CI runs the
   others).
5. The PR body shows a before / after screenshot in Auto of a page with a linked wide image and a
   paragraph of a narrow then a wide image (no username or home folder in the image).

## Questions for the Chief of Staff

1. **Images in other elements.** The request names a link "or another element". This spec counts an
   image bare or alone in a direct-child link only; an image in a `picture` (the light/dark theme
   images of `htmlBlockStyles.ts`), a `span` or a nested link is still not measured. Should a
   `picture` (or any single-child inline wrapper) count as well?
2. **Figure mark of a linked image.** A lone unlinked image is centred as a figure in every mode
   (LAYOUT-022); a lone linked image is not, so in Margin, or in Auto when it fits the column, it
   stays left-aligned. Should a linked image alone also get the figure mark (a LAYOUT-022 change),
   or stay out of this CR?
3. **Relative-sized images in a mixed paragraph.** This spec reads "within the limits LAYOUT-023
   sets for a single image" as: a `%`/`em`/`rem` image adds no width, and the paragraph is skipped
   only when every image is relative-sized; and a hidden (`display: none`) image adds no width.
   Confirm, or say if one relative-sized image should keep the whole paragraph in the column.
