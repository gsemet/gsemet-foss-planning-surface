# A right-to-left list item has its bullet on the right

## 1. Goal

In a list mixing Arabic and English items, an Arabic item has its bullet or number on the right,
beside its text. An English item looks as it does today. The same holds in an exported HTML file.

"Arabic" below stands for any right-to-left text, Hebrew included.

## 2. What was found

Reproduced on `origin/main` `adea5c41`: a sample document went through the project's renderer, its
sanitizer and its preview style sheet, in Chromium outside VS Code. The HTML export was read in the
code, not run.

| Item | Today |
| --- | --- |
| Arabic item, bulleted or numbered, nested or in a quote | Text on the right, bullet or number on the left |
| Arabic task (`- [x]`) or radio choice (`- (x)`) | Box beside the text, but outside the right edge of the column and touching the text |
| English item | Correct |

There are two causes:

1. **The item never becomes right-to-left.** The renderer puts the text of every item in a paragraph
   (`<li><p>…</p></li>`), and the sanitizer gives `dir="auto"` to both. A browser that works out the
   direction of the `li` skips the children that have their own `dir`: it finds no text and falls
   back to left-to-right.
2. **The style sheet has no room for a bullet on the right.** The 2em indent is on the list, so on
   the left. With cause 1 alone fixed, the bullet hangs outside the column (tried), and an English
   item nested in an Arabic one moves 2em to the left (tried).

The export copies the content of the page and carries the same style sheet, so one fix covers both.

## 3. What changes

### 3.1 Direction of an item: `src/core/security/html-sanitizer.ts`

When the first child element of an `li` is a paragraph or a heading without a `dir` of its author,
the sanitizer no longer adds `dir="auto"` to that child. The `li` keeps `dir="auto"`, takes its
direction from that text, and the child inherits it.

- The first letter that has a direction decides, as today for the text: an item that starts with an
  English word or an English `code` word is left-to-right, and so is an item with digits only.
- The later paragraphs of the item keep their own `dir="auto"`.
- A `dir` written by the author is kept, as today.

The file has 796 lines and the limit is 800: move code to another file of the folder if the change
does not fit. Never add the file to the size baseline.

### 3.2 Place of the bullet: `src/core/preview/styles/contentLayoutStyles.ts`

- An item whose direction differs from the direction of its list gets the 2em indent on its own
  starting side. The tried rule:

  ```css
  #sphinx-myst-preview-content :is(ul, ol):dir(ltr) > li:dir(rtl),
  #sphinx-myst-preview-content :is(ul, ol):dir(rtl) > li:dir(ltr) { margin-inline-start: 2em; }
  ```

- The existing rule `:where(ul, ol) { padding-inline-start: 2em; }` stays as it is.
- The space after a checkbox (`.myst-checkbox`) and after a radio control (`.myst-radio`) goes on the
  side of the text: `margin-inline-end: 0.35em` replaces the fixed right margin. This also corrects a
  box in an Arabic paragraph.

### 3.3 The result

| Item | Bullet, number or box | Text |
| --- | --- | --- |
| Arabic, at the top level | On the right, inside the column | Ends 2em before the right edge |
| Arabic, in an Arabic item | On the right | Ends 2em further in than its parent |
| Arabic, in an English item | On the right | Ends 2em before the right edge, like a top-level one |
| English, at the top level or in an English item | Unchanged | Unchanged |
| English, in an Arabic item | Unchanged | Starts at the same place; its right limit is 4em further in (question 1) |

Two other lists use the same elements:

- **The table of contents written in the page** (`[TOC]`, `src/core/preview/styles/tocStyles.ts`):
  an Arabic entry follows the same rule, with the 1.4em indent of that list.
- **The lists of the properties table** (`.okf-list-preview`): they draw their own dash, already on
  the correct side. The new rule must not reach them.

### 3.4 Requirements, tests in place and CHANGELOG

- `SwRS-MDOKFSTUDIO-GFM-003`: a new scenario for the bullet, number and box of a right-to-left item,
  with the cases of 3.3. S2 says that the first paragraph or heading of a list item takes the
  direction of the item. The main sentence says that the text of a list item leaves room for its
  bullet.
- `SwRS-MDOKFSTUDIO-GFM-001`, S3: the 2em indent is on the side where the item starts.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- One `fix` line under `## Unreleased` in `CHANGELOG.md`, in plain words.

The writing skill does not change: no syntax changes.

## 4. Out of scope

- Block quotes: an Arabic quote keeps its bar on the left.
- An item that starts with something other than a paragraph or a heading (a quote, a code block, a
  table): its bullet stays where it is today.
- Raw HTML where the author gives a `dir` to the paragraph inside an `li`.
- The edit mode handles that move list items: they stay on the left of the list.
- The table of contents column beside the page.
- Files exported before: they must be exported again.

## 5. Evidence

The position of a bullet cannot be read from the page's elements. The Chromium tests read it from the
painted pixels: ink in the strip on the right of the text, none in the strip on the left. They build
the page with the real renderer and page builder, as `test/page/coreReq.direction.requirements.test.ts`
does, which is a good place for them.

- **C1**: in a bulleted list that mixes English and Arabic items, each Arabic item has its bullet on
  the right of its text, inside the column. The test fails on the code before the change.
- **C2**: the same for a numbered list; the numbers keep their order (1, 2, 3).
- **C3**: the same for a task list and a radio choice list: the box is on the right of the text,
  inside the column, with a gap before the text. A click on the box of an Arabic task still changes
  its own line of the source.
- **C4**: the same for nested lists: Arabic in English, Arabic in Arabic, and English in Arabic.
- **C5**: in a document of C1 to C4, the bullet and the start of the text of every English item are
  at the same place as before the change. A document with only English lists gives the same picture
  before and after.
- **C6**: an item of two paragraphs, an item that starts with a heading, an item with bold text
  first, an item that starts with an English word followed by Arabic, and an item with digits only
  each follow 3.1.
- **C7**: a list inside a block quote and a raw HTML `<ul dir="rtl">` keep every bullet inside their
  box, on the side of the item's own direction.
- **C8**: a unit test in `test/security/html-policy.test.ts` covers the rule of 3.1: first paragraph,
  first heading, second paragraph and a `dir` of the author. The existing assertions of the test
  "emits dir=auto on block elements and keeps only ltr, rtl and auto" pass unchanged.
- **C9**: an HTML file exported from a page with the lists of C1 to C4, opened in Chromium, shows
  the bullets, numbers and boxes on the same sides as the preview.
- **C10**: after a switch to edit mode and back, and after an English item is changed to Arabic in
  the source with the preview open, each bullet is on the side of its text.
- **C11**: an Arabic entry of a `[TOC]` has its bullet on the right, inside the column. A list in the
  properties table with an Arabic value gives the same picture before and after.
- **C12**: `walk PREVIEW-001 S2` in `test/walks/preview.test.ts` passes with its assertions unchanged,
  and so do the visual scenarios `rendering-core/v17-cjk-rtl-light-900` and
  `rendering-core/v18-cjk-rtl-light-460`.
- **C13**: the pull request shows a before and after picture of one page with the lists of C1 to C4,
  at 900 px and at 460 px. Nothing scrolls sideways at 460 px.

## 6. Questions for the Chief of Staff

1. **English item nested in an Arabic item.** Its bullet and the start of its text do not move, but
   its lines have 4em less room on the right, so a long line wraps sooner. `02-answers.md` says that
   left-to-right items do not change. Is this accepted? The specification proposes yes: the Arabic
   parent needs that room for its own bullet.
2. **Arabic item nested in an English item.** It ends at the same place as a top-level Arabic item,
   so only the shape of its bullet shows the level. Is this accepted? The specification proposes yes.
3. **Radio choice lists and the `[TOC]` in the page.** `02-answers.md` names ordered, task and nested
   lists only. The specification includes these two, because the change of 3.1 and 3.2 reaches them
   anyway. Is this accepted?
