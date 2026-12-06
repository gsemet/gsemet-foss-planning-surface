# CR-543 Amendment 1: inline markers in tables, lists and admonitions (investigation)

Worktree `batch-11-CR-543` at 8e4be98, read only. Everything below marked "proved" was run, not read:
the project's own `renderMyst`, `planNewThread`, `readThreadSource`, `markdownTable.ts` tools and the
page's `planThreads` (commentPlan.ts bundled by esbuild, run in Chromium through playwright-core),
plus markdown-it 14 from `node_modules` (default preset, `html: true`, so GFM tables are on).

Probes and their outputs, all in this folder:

- `amend1-probe.cjs` + `amend1-cases.cjs` -> `amend1-probe.out.txt` (40 cases), `amend1-probe2.out.txt`
  (the `P2` cases: first line of admonitions, alerts and list-tables). For each case: what today's
  planner writes, the exact inline form, the "start at the end of the previous line" form and the
  other forms tried, each judged three ways: `studio` (renderMyst HTML without the marker elements,
  as the planner's `comparable`), `plain` (markdown-it HTML with markers removed), `plainText` (the
  text Chromium shows for the markdown-it HTML), and `highlight` (the text runs `planThreads` marks,
  joined by `|`).
- `amend1-table.cjs` -> `amend1-table.out.txt`: table edits on a cell holding markers, and the
  thread state `readThreadSource` gives after each.
- `amend1-title.cjs` -> `amend1-title.out.txt`: option (b) below, with the page skipping generated
  admonition titles (commentPlan.ts patched in memory only, at bundle time).
- Run: `node --import file:///<worktree>/scripts/register-myst-patches.mjs <probe> <worktree>`.

Not run: any test suite, `just check`, `just preflight`. No project file changed, nothing committed.

## 1. Containers: today, and a placement that keeps both renders and highlights exactly

### 1.1 What today's code writes

`WHOLE_BLOCKS` in `src/core/comments/inFilePlacement.ts:103` holds `"table"`, and `inlineOffset`
(line 85) takes only `para` and `atx` lines. On top of that, the page sends a block selection
for any selection inside one table (`src/page/modules/commentCompose.ts:207-208`). Proved results:

| Selection | Today writes | Today's highlight |
| --- | --- | --- |
| Any pipe-table cell, a range over cells, a `{table}` directive cell, a cell of a table inside a note | block markers around the whole table (or the whole note) | every cell (`Step\|Time\|Backend\|120 ms\|Frontend\|80 ms`) |
| Middle of a list item, a colon note, an alert, a nested note, a list in a note, a colon list-table cell | exact inline markers | exact |
| First character of a list item, an admonition line, an alert line, a list-table cell, a paragraph after a blank line | block markers around the whole top-level block | the whole block (`First item\|Second item text\|Third`, `Note\|First line of note.…`) |
| A `{csv-table}` cell | block markers around the whole table | every cell |

Already wrong today (found by the probe): inside a backtick-fenced directive (```` ```{warning} ````,
```` ```{list-table} ````) the planner writes inline markers (Studio unchanged, highlight exact),
but a plain reader shows that fence as a code block, and the markers become visible text there
(`Body &lt;!-- COMMENT:t_probe001:start --&gt;text…`). This breaks REVIEW-226 S4 "no `COMMENT:`
text shows". The current test only checks a colon note. See 1.4.

### 1.2 Placements proved safe in both readers with the exact highlight

| Container, selection | Placement (S = start marker, E = end marker) |
| --- | --- |
| Pipe cell, middle or the whole cell text | inline: `\| Backend \| S120E ms \|`, `\| S120 msE \|` |
| First cell of a row with a leading pipe | inline after the pipe: `\| SBackendE \| 120 ms \|` |
| Range over cells or rows | inline at both ends: `\| Backend \| S120 ms \|` / `\| FrontendE \| 80 ms \|`, highlight `120 ms\|Frontend` |
| Header first cell of a table without leading pipes | exact inline at the line start, `SStepE \| Time`, works in both readers (the table rule wins over the HTML block on the header row); S at the end of the line before the table, or a leading pipe, work too |
| Body row of a table without leading pipes | S at the end of the previous body row; for the first body row, at the end of the header row (skip the delimiter row): `Step \| TimeS` / `--- \| ---` / `BackendE \| 120 ms` |
| `{table}` directive cell, its first cell too | inline, as a pipe cell |
| Cell of a table inside a note | inline, as a pipe cell |
| List item middle, range over items, nested-note middle, alert middle, list-in-note middle | inline (today's behaviour) |
| Item starting with emphasis or strong | inline inside the delimiter: `- **SBoldE**` |
| First character of a list item (tight, loose, ordered, nested, a list in a list-table cell, a range from it) | S at the end of the previous non-blank text line: `- First itemS` / `- SecondE item text` |
| First character of a list-table cell | S at the end of the previous cell line: `* - BackendS` / `  - 120 msE` |
| First character of a paragraph after a blank line (top level or inside a note) | S at the end of the previous text line, or a block marker line before the paragraph |
| First block of the document | S alone on a line before the block |
| First body line of a titled admonition or a titled list-table | S at the end of the title line: `:::{note} My titleS` / `FirstE line.` |
| First line of a note whose opening line is followed by a blank line | a block marker line after the blank line |
| Start of a later line of the same paragraph | today's rule (end of the previous line). The highlight then starts with the soft break (`"\nSecond"`): the page should trim whitespace at both ends of a highlight |
| An end (E) anywhere in a text line | inline at the offset: an end marker never opens a line |

Highlight over several cells or items: `between()` in `src/page/modules/commentPlan.ts` walks the text
runs in document order between the two marker elements and skips layout whitespace. A range over
cells is therefore highlighted row by row, left to right, like a browser selection (proved:
`120 ms|Frontend`, `Time|Backend` for a list-table across rows, `item text|Third` across items).
No page change is needed for that.

### 1.3 The line-start `<!--`: which form solves it

A `<!--` at the start of a line's content (after indentation, `- `, `* - `, `> `) starts a CommonMark
HTML block in both readers: the rest of the line is no longer text (proved: Studio drops the text,
markdown-it leaves the line unwrapped, and the page shows a badge). Solved forms, proved in both
readers with the exact highlight:

1. **The end of the previous non-blank text line** (list items, list-table cells, rows without a
   leading pipe, paragraphs after a blank line, titled directives). It fails, and the render check
   rejects it, when that line is:
   - a delimiter row (use the header row instead);
   - a fence close: ```` ``` ````S makes the fence fail in both readers;
   - an untitled directive opening `:::{note}`S: S becomes the argument and the title "Note" goes
     empty in Studio;
   - an alert opening `> [!NOTE]`S: Studio no longer sees an alert;
   - an option line (`:class: x`).
2. **A block marker line before the top-level block** (first block of the document, a paragraph
   after a blank line), or after a blank line inside a container.
3. **An indented block marker line inside the previous list item**: for an item that follows an item
   ending in a fence (`- one\n\n  ```\n  code\n  ```\n- two words`), `  S` on its own line after the
   fence. The plain reader is unchanged and the highlight is exact (`two`), but Studio is changed:
   its parser wraps the item's HTML node in a paragraph and renders an extra `<p></p>`. It works once
   `commentMarkers.ts` unwraps a paragraph that holds only marker elements. Without that change, a
   block marker at column 0 splits the list (both readers changed).

### 1.4 Cases that cannot meet both readers as the code stands (hand back blocked if not decided)

Case A. The first body line of an **untitled colon admonition or an alert** whose text follows the
opening line directly. Exact source texts (S at the selected `First` / `Alert` / `Inner`):

```text
Intro.

:::{note}
First line of note.
Second line.
:::
```

```text
Intro.

> [!NOTE]
> Alert body text.
> More text.
```

```text
::::{note}
Outer text.
:::{tip}
Inner text.
:::
::::
```

```text
:::{note}
:class: x
First line.
:::
```

For these, every form fails at least one condition:

- Exact inline breaks both readers.
- The end of the opening line breaks Studio (it empties the title, or the alert stops being an
  alert).
- Option (a), a block marker line inside the container (`:::{note}\nS\nFirst…`, `> [!NOTE]\n> S\n> Alert…`):
  Studio is unchanged and the highlight is exact (`First`, `Alert`, `Inner`). In markdown-it the
  paragraph `:::{note} First…` splits into two paragraphs. The visible text is the same
  (`plainText=same`), but the HTML is not. GitHub's own alert handling of
  `> [!NOTE]\n> <!-- … -->` cannot be proved offline.
- Option (b), S on a block marker line before the container, or at the end of the previous text
  line (`Outer text.S` for the nested tip): both readers are unchanged (proved). The highlight is
  `Note|First`, `Note|Alert`, `Tip|Inner`, because it takes in the generated title. **With the page
  skipping generated titles it becomes exact** (proved in `amend1-title.out.txt`: `First`, `First`,
  `Alert`, `Inner`). This needs two changes:
  - the renderer marks a title it generated (no authored argument; every GitHub alert) with an
    attribute, for example `data-okf-generated-title`;
  - the page adds that attribute to its SKIP list.

  Side effect: a range from a paragraph into such a note highlights `tro.|First`, without "Note".
  **Recommended: option (b)**. It meets both readers and the exact highlight, and needs no new
  marker form.

Case B. **Backtick-fenced directives**, ```` ```{note} ````, ```` ```{warning} ```` and
```` ```{list-table} ````. Studio's own pipe-to-list-table conversion writes this form
(`amend1-table.out.txt`). To a plain reader the whole fence is a code block, so any inline marker
inside it shows as text. Today's code already does this (1.1). Exact source text:

````text
```{list-table}
:header-rows: 1

* - Step
  - Time
* - Backend
  - 120 ms
```
````

No placement inside the fence can meet both readers. The choices:

- (i) Accept it and say so in REVIEW-226 S4. The plain reader already shows the directive's raw
  source; the markers are only more raw source in that code block. Highlight exact.
- (ii) Widen to the whole block. The amendment forbids this for list-tables and admonitions.
- (iii) Write list-tables with colon fences (`:::{list-table}`). The probe proved that colon
  list-tables meet both readers, first cell too.

This needs a decision: it is the amendment's "cannot meet both, hand back blocked" case.

Case C. **`{csv-table}`**: its body is raw CSV, so a marker becomes cell text in Studio too. It
takes no inline marker: it stays a whole block, like code. This is not a "table with text cells"
in the amendment's sense. Say so in REVIEW-226.

## 2. Studio's table edits with markers in a cell (proved, `amend1-table.out.txt`)

| Edit (markdownTable.ts) | Result | Thread |
| --- | --- | --- |
| Cell editor: the value shown (`tableCellEditor.ts:287`) | the raw text, markers included: `"<!-- COMMENT:t_a:start -->120<!-- COMMENT:t_a:end --> ms"` | n/a |
| Cell edit that keeps the markers (`120` to `150` between them) | markers kept | anchored |
| Cell edit that retypes the cell (`150 ms`) | markers gone | orphaned: "both markers are missing" |
| Row insert before or after, column insert before or after | markers kept with their cell | anchored |
| Row move, column move | markers move with their cell | anchored |
| Delete the row, or the column, that holds both markers | markers gone | orphaned: "both markers are missing" |
| Range over two rows: move the end row above the start row | order swapped | orphaned: "the end marker comes before the start marker" |
| Range over two rows: delete the end row | end gone | orphaned: "the end marker is missing" |
| Range over two rows: column move | kept | anchored |
| Convert pipe to list-table | kept in the cell | anchored |
| Convert list-table (S at the end of the previous cell) to pipe | `\| Backend<S> \| 120<E> ms \|` | anchored |
| List-table: cell edit through `parseListTable`, row move, column move | kept | anchored |
| **Convert to HTML table (`toHtmlTable`, action `htmlTable`, `tableEditActions.ts:97`)** | **markers escaped to `&lt;!-- COMMENT:t_a:start --&gt;`: visible text in the page** | **orphaned, and the marker text shows** |

The thread block sits after the table, so no row or column edit touches it: an orphaned thread is
always listed, never lost. The amendment holds for every edit except one, which must change:
`toHtmlTable` must keep `<!-- COMMENT:… -->` raw inside the `<td>` (an HTML comment is valid there;
check that the renderer still makes a hidden marker element of it inside raw HTML), or the
`htmlTable` action must refuse while a cell holds a marker. The cell editor showing the raw markers
is a usability point, not a breach: retyping the cell orphans the thread, and that is listed. It is
the same today for any block editor (docs/user/review-comments.md, "The markers are part of the
source"). Whether the cell editor should hide the markers and put them back is a product question
the amendment does not ask. Not proposed.

## 3. Every place that says tables, lists or admonitions are anchored or highlighted whole

Code:

- `src/core/comments/inFilePlacement.ts:103`: `WHOLE_BLOCKS` holds `"table"`. Lines 84-85: the
  comment "tables … take no marker" and the `para`/`atx` test. Lines 87-89: line start only within
  one paragraph. Lines 125-129: mixed attempts only across two blocks. Header comment lines 2-6
  ("widens to the whole top-level block").
- `src/page/modules/commentCompose.ts:207-208`: the one-table shortcut. Line 21, doc comment: "or,
  inside one table …, the range of lines of the blocks".
- `src/core/comments/inFileFormat.ts:37`: "whole blocks (a table, a block editor)".
- `src/core/mapping/rawCopyAlignment.ts`: `alignRendered` returns undefined for rows without
  leading pipes (probe `amend1-align.cjs`), so such a cell edge would fall back to a block selection.
- `src/page/modules/commentPlan.ts:302-304`: the badge comment names tables and lists as skipped
  content for badges. That is still true for badges; no change.
- `test/probe/perf547Measure.ts:19-21`: "a selection in a table becomes a thread around the whole
  table, which is highlighted in every cell". The perf probe avoids tables for that reason; the
  comment changes (and the probe could then use table cells).

Requirements (both proposed in this PR, so they can be edited):

- `SwRS-MDOKFSTUDIO-REVIEW-226`:
  - description line 10, and normative line 58: "widening an end to its whole top-level block
    where no inline marker fits";
  - S1 row 67 (list item, admonition: keep and extend to cells, nested containers, the first
    character);
  - S2 row 73 "A cell of a table | Block markers surround the whole table" (replace);
  - S2 row 74: add figures and diagrams; row 76: the line-start rule now moves the marker instead
    of widening;
  - S4 line 92: the CommonMark check must say which preset. Today's test uses
    `MarkdownIt("commonmark")`, which has no tables, and backtick directives need the Case B
    decision;
  - S6 row 108 "Both ends in one table | the source lines of the whole table, as a block selection"
    (replace).
- `SwRS-MDOKFSTUDIO-REVIEW-049`: description line 9 and normative line 44 ("SHALL send the lines of
  the blocks instead for a selection inside one table"), and S4 row 70 "A selection inside one table
  | … whole blocks". Its verification notes name the commentCompose test of line 172.
- Unchanged, checked: REVIEW-227 (a range with no text gets a badge), REVIEW-229 row 77 (a
  comments-file quote not found takes the whole block: a fallback, not a table rule),
  REVIEW-215 (the properties table), CORE-058 and TABLE-013 ("the whole table" there means the
  edit unit, not comments).
- `requirements/tiers/log.md`: a dated entry for the amendment.

User documentation:

- `docs/user/review-comments.md:25-26`: badge "a code block, a diagram or math". It stays true; add
  that a table cell highlights its text.
- `docs/user/review-comments.md:55-59`: "Elsewhere (… at the start of a line, in a table, a fenced
  block or a diagram) the range widens to the whole block". Remove "at the start of a line" and "in
  a table"; add figures; say where a line-start marker goes.
- `docs/user/editing.md:120-121`: the Thread action "is not offered … in a table cell". This is the
  block editor's Thread action (PALETTE-114), not the selection comment. The amendment does not ask
  to change it; leave it as is, or note it as a follow-up.

Writing skill:

- `skills/writing-for-markdown-okf-schema-studio/SKILL.md:50` and `references/examples.md:176-182`
  show one paragraph example and say nothing about tables. The user's review comment (2 replies,
  stop using `<!-- THREAD`) is already planned for round 4. Add one line to the rules: markers go
  inline in a table cell or list item too, never at the start of a line's content (put the start
  marker at the end of the line before), and the thread block goes after the whole table or list.

CHANGELOG: `CHANGELOG.md:5-8` does not mention tables. Optional: "a comment on a table cell
highlights only the selected text".

Tests and visual scenarios:

- `test/core/comments/inFilePlacement.test.ts:96-110`: the test "an end that takes no inline
  marker widens to its whole block" has the table row (line 97, 99). Move it to the inline test and
  keep code, math, code span and role there. Line 55, `visible()`: the `commonmark` preset has no
  table rule. Use the default preset for the table rows, or the check proves nothing for cells.
- `test/page/modules/commentCompose.test.ts:172`: "a selection inside one table posts the whole
  table, …". Invert it: the ends are posted.
- `test/visual/fixtures/45-review-threads.md:29-36`: thread `t_visual03` is written as block markers
  around the whole table. Rewrite it inline around one cell's text, for example `on-call` of
  "Drain". Then update:
  - `test/visual/scenarioAssertions.ts:467` (lines 29, 36 of the anchor);
  - `scenarioAssertions.ts:545-547` ("every cell of the surrounded table is highlighted", count 6):
    one mark in one cell, and no mark in the other cells;
  - `test/visual/scenarioDefinitions2.ts:1265-1267`, the description "a thread around a table
    highlighting its cells";
  - the baseline image of that scenario.
- `test/integration/realInput/tableCommentUndo.ts:37`: already inline in a cell, written by hand. It
  stays valid (the row delete orphans it, and undo brings it back).
- `<CR>/work/pr-body.md`, to rewrite:
  - line 91 "tables get a whole-table thread";
  - line 89 (widening);
  - lines 132-133 "a whole-table comment needs both ends in the same table";
  - line 192 "whole-table comment";
  - line 203, the human decision "Code blocks, diagrams and tables are anchored around the whole
    block for now". Replace it with Amendment 1 and its date.
  - Line 137 ("in a table cell", the Thread action) stays.
- `.agents/glossary/common.md`: nothing about comment anchoring. No change.

## 4. Coder checklist

Files:

- [ ] `src/core/comments/inFilePlacement.ts`:
  - [ ] Remove `"table"` from `WHOLE_BLOCKS`. Add `"directive:figure"`, `"directive:csv-table"` and
    the diagram directives (amendment: code, diagrams, figures, math). Read the `TopBlock.type`
    names in `inFileSource.ts`; the probe did not check them.
  - [ ] `inlineOffset`: also accept `table` lines. A start offset is mid-line when only `|` and
    spaces come before it on a row with a leading pipe (proved).
  - [ ] Line-start rule: when `LINE_LEAD` (plus a leading `|`) matches the start, try the end of the
    previous non-blank line. For a body row whose previous line is the delimiter row, use the end
    of the header row. This applies to any line kind of the same top-level block (list items,
    list-table cells, directive bodies, rows without pipes), not only to the same paragraph. The
    render check rejects the failing lines (fence close, untitled opening, alert opening).
  - [ ] Mixed attempts inside one block: try {S block line before the block, E inline} (and the
    mirror, {S inline, E block line after}) after the exact attempts and before the whole-block
    attempt. This is option (b) of Case A.
  - [ ] Add a plain-reader check to the attempt loop. markdown-it, default preset, `html: true`:
    the visible text, or the HTML with markers removed, is unchanged. Today only Studio is checked,
    so option (a) or a column-0 marker would pass. Apply Case B's decision here: if (i), skip the
    plain check inside backtick directive fences and say so.
  - [ ] Keep the attempt list short: every attempt renders the whole document twice (O-94 times).
  - [ ] Update the header comment, and the comments at lines 84 and 102.
- [ ] `src/page/modules/commentCompose.ts:207-208`: remove the one-table shortcut, and fix the doc
  comment at line 21.
- [ ] `src/core/mapping/rawCopyAlignment.ts`: align rows without leading pipes, so a cell edge of
  such a table maps to an offset.
- [ ] `src/core/render/` (mystNormalize.ts or the admonition renderer): mark generated admonition and
  alert titles (`data-okf-generated-title`). This is option (b); the place is not proved, only the
  page effect is.
- [ ] `src/page/modules/commentPlan.ts`:
  - [ ] SKIP gains `[data-okf-generated-title]`;
  - [ ] trim whitespace-only text at both ends of a highlight (`"\nSecond"` becomes `Second`).
- [ ] `src/core/render/commentMarkers.ts`: unwrap a paragraph that holds only marker elements (the
  item after a fenced item, 1.3 point 3). The alternative is to name that case as refused or
  widened.
- [ ] `src/page/modules/markdownTable.ts` `toHtmlTable` (or `tableEditActions.ts` `htmlTable`): keep
  comment markers raw, or refuse while a cell holds one.
- [ ] `src/core/comments/inFileFormat.ts:37`: fix the comment.
- [ ] `test/probe/perf547Measure.ts:19-21`: fix the comment.
- [ ] Requirements:
  - [ ] REVIEW-226 (description, normative, S1, S2, S4 preset and Case B, S6);
  - [ ] REVIEW-049 (description, normative, S4 row 70);
  - [ ] `just requirements-update`, and a `log.md` entry.
- [ ] `docs/user/review-comments.md:23-26, 55-59`.
- [ ] Writing skill `SKILL.md:50` and `references/examples.md`: the table and list rule, plus the
  planned 2-reply example.
- [ ] `<CR>/work/pr-body.md`: lines 89, 91, 132-133, 192, 203; list the REVIEW-226 and REVIEW-049
  changes as proposed.
- [ ] Visual: fixture 45 `t_visual03` inline in one cell; `scenarioAssertions.ts:467, 545-547`;
  `scenarioDefinitions2.ts:1265-1267`; the baseline.

Tests the amendment asks for. Each row asserts the written source, Studio unchanged, markdown-it
(default preset) unchanged, and no `COMMENT:` text visible. Add the highlighted text through
`planThreads` in Chromium, or the jsdom page test where it suffices.

- [ ] `inFilePlacement.test.ts`, inline rows:
  - [ ] a pipe cell middle;
  - [ ] the whole text of a pipe cell;
  - [ ] the first cell of a row;
  - [ ] a range over two cells, and over two rows;
  - [ ] a body row first cell of a table without leading pipes (S at the end of the header row);
  - [ ] a `{table}` cell;
  - [ ] a colon list-table cell, middle and first character (S at the end of the previous cell);
  - [ ] a list item, first character (S at the end of the previous item);
  - [ ] a nested item;
  - [ ] a list inside a list-table cell;
  - [ ] a list inside a note;
  - [ ] a table inside a note;
  - [ ] a nested note middle;
  - [ ] an alert middle;
  - [ ] a titled note, first line (S at the end of the title);
  - [ ] an untitled note, first line (option (b): S line before the note, highlight `First` with
    generated titles skipped);
  - [ ] an alert, first line;
  - [ ] the first block of the document;
  - [ ] a paragraph after a blank line inside a note.
- [ ] `inFilePlacement.test.ts`, still whole: a fence, math, mermaid, a figure, `{csv-table}`; for
  backtick directives, the outcome of Case B.
- [ ] `commentCompose.test.ts`: a selection inside one table posts its two ends, not a block.
- [ ] Page highlight: a range over cells or items highlights only that text, row by row (the
  `between()` order, proved). Generated titles are skipped. The soft break is trimmed.
- [ ] `markdownTable` / `tableEditActions` tests:
  - [ ] the markers stay in their cell on row and column insert, move and convert;
  - [ ] a row or column delete orphans the thread with its reason;
  - [ ] the HTML conversion keeps the markers raw, or refuses.
- [ ] One Chromium proof of a comment on text in a table cell. For example, a test in
  `test/page/commentThreadActionInChromium.test.ts` style (`buildPage`, `openPage`):
  1. select `120` in a pipe-table cell of the real preview;
  2. check the posted create message carries range edges;
  3. run `planNewThread` on it and check the source is `| Backend | <S>120<E> ms |`;
  4. render the result and check exactly one `mark[data-okf-comment-thread]`, with text `120`,
     inside that `td`.

  The feature clip then films the same thing in real VS Code.
