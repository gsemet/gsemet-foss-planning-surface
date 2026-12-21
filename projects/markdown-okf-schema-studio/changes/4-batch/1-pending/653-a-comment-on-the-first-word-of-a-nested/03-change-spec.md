# Make a first-word comment start on the word the reader selected

Short name: `nested-first-word`. Destination: running batch batch-16. Priority: P1.
Order: after CR-652 (`consecutive-comments-orphan-existing-thread`), before `edge-to-block-start`.

## Goal

A reader who comments on the first word of a block gets a thread that starts on that word: in the highlight, in the
thread's passage, in the edge grips and when an edge is moved. Today the start marker is written at the end of the text
before the block. In several cases the highlight then covers text the reader did not select, and in many the comment has no grips.

Two things change:

- **Writing.** The marker leaves the previous paragraph wherever the page of **every measured Markdown reader** stays
  unchanged. It goes **alone on its own line**, just before a plain paragraph, or just above the opening line of the admonition,
  grid, tab set, dropdown, list or footnote that starts with the word.
- **Reading.** Studio works out that such a marker means the first word of the text below it, not the container's opening
  line, options or title. No new marker form is added.

```text
Intro.

<!-- COMMENT:t_x:start -->
:::{note}
:class: x
Inner<!-- COMMENT:t_x:end --> word.
:::
```

Some blocks have no such safe place. They are the open questions at the end, and their rows are **not decided**.

A permanent test compares the readers, so a place that changes one of them cannot ship.

**Is the plain paragraph the same defect? Yes.** The same rule in the same code writes `Intro.[S]`, a blank line, then
`Inner[E] text.` The scope is therefore every block whose first word opens a line. For a plain paragraph the highlight is
already right and only the marker's place is wrong.

In this document `[S]` and `[E]` are the start and end markers, `<!-- COMMENT:t_x:start -->` and
`<!-- COMMENT:t_x:end -->`.

## The decisions this follows

- Other readers' pages do not change: no extra paragraph, no moved text, no broken Markdown. Studio's rendering may change.
- GitHub alerts are included.
- A new CFM version if 0.1 is published. CR-652 keeps its edit of CFM 0.1, and 0.2 starts from that text.
- A line never starts with the start marker followed by text. This replaces the first form of answer 1 ("inline, right
  before the word") at the start of a line, because that form breaks every reader. It stays for words that do not open a line.
- A line that holds only the start marker is used where the measures show no change.
- The placement follows only from the measures. A place that changes one reader's output for a kind of block is not used for it.
- A place is refused only when it changes a reader that the end marker alone leaves unchanged.
- A comment on a word of a title may go around that word.
- GitHub's lost space in the hidden label of a commented heading is an accepted limit (see "Accepted limits").
- **No new marker form** (owner): no start marker after the word. Studio resolves the start when it reads.
- **Not glued to the previous paragraph** (owner, 2026-12-21): `Intro.[S]` is refused as the place for the first word of an
  admonition, card, list item or footnote. The marker goes alone on its line, directly above the container's opening line,
  after a blank line, wherever the measures show it safe. This replaces two earlier choices: the end of the text before the block, and,
  for a second card or an admonition after a sibling, the end of the sibling's text.
- A marker written by hand at the end of the line before a titled container does not include the title (Chief of Staff).
- The highlight may include the title when a titled admonition has no text line before it (Chief of Staff, before the owner's
  objection). **The owner's form does not allow this one as it is**: the reading rule below never includes the title. Question 6 asks to
  replace it.

## Reproduction

The planner (`planNewThread` in `src/core/comments/inFilePlacement.ts`) and the renderer (`renderMyst`) were run on `main` at
`66d7ea18`, with the selection given as source offsets. Not done yet: a real Studio window, and a selection made on the
page. The first round does both before it changes code (see "Evidence").

### The start marker leaves the block, the highlight is right

| First word of | Where the start marker goes today |
| --- | --- |
| A paragraph after a paragraph | End of the previous paragraph: `Intro.[S]` |
| A paragraph right under a heading | End of the heading: `# H[S]` |
| A list item after another item | End of the previous item: `- one[S]` |
| The first item of a list or task list, or a quote | End of the paragraph before; with none, a line of its own before the whole block |
| The second paragraph of a quote | End of the quote's first paragraph: `> One[S]` |
| An untitled admonition after a paragraph, with or without an option line or a blank line | End of that paragraph, outside: `Intro.[S]` |
| An untitled admonition in an admonition, after text of the outer one | End of the outer text |
| An untitled admonition that is the first child, 2 or 3 levels deep | End of the paragraph before the **outermost** admonition |
| The same, as the first block of the document | A line of its own before the outermost admonition |
| An untitled admonition in a titled card, after text of the card | End of the card's text |
| The first card of a grid, untitled | End of the paragraph before the grid |

For the admonitions and the card, the thread also has **no edge grips**: `textBetween()` takes `:::{note}` for the first
character of the passage, so the thread gets no `retarget: "text"` and its edges cannot be moved.

### The highlight is wrong too

| Commented word | Text highlighted today |
| --- | --- |
| First word of a titled admonition with an option line, after a paragraph | The title and the word |
| First body word of a titled card, first word of the first tab | The title (all the tab titles) and the word |
| First word of an untitled admonition that opens a titled one | The outer title and the word |
| First word of an admonition that follows a closed sibling inside another admonition | `One. Inner`: the sibling's text is included |
| First word of the second untitled card of a grid | `One. Inner`: the first card's text is included |
| First word of a paragraph right after an inner admonition closes, no blank line | `One. Inner` |
| First word of a footnote | The whole footnote |
| **Any** word of an admonition title, nested or not | The whole outermost admonition |
| **Any** word of a card or tab title | The whole grid or tab set |

### The comment is refused

An admonition, or a top-level paragraph, that starts on the line right after `:::` with no blank line: Studio answers "The
comment cannot be placed here."

### Cause

- `inlinePlaces()` never writes a start marker at the beginning of a line of text, and that is right. But it always falls back
  to the end of the previous text line, whichever block that line belongs to. When that line opens a container, its
  `while (opening)` loop climbs out of every nested opening.
- When the inline place fails the page checks, `attempts()` widens the start to the top-level block.
- A word of a title gets no inline place, so both ends widen to the top-level block.
- Reading takes the first character after the marker as the start of the passage, even when it belongs to `:::{note}`, an
  option or a title.

The placement is a specified rule, not a slip: `SwRS-MDOKFSTUDIO-REVIEW-046` S1 and CFM 0.1 ("when the passage opens a line, the
start marker goes at the end of the line before"). Both change with the code.

## The differential matrix

### Method

- **Documents.** 102 kinds of block and first-word situation; the first, a middle and the last word of each; every candidate
  place; LF and CRLF. That is 3,562 documents. A second run measured the places that lie in an earlier block, in 53
  situations (212 documents). A third run measured the owner's form, the marker alone on its line above the container, in 293
  situations (1,172 documents): each container, depth and list level, after each kind of earlier block, with and without the blank line.
- **Comparison.** For each reader, the page of the source without markers or thread block must equal the page with them, after
  the comments themselves are dropped and white space that a page does not show is removed. The comparison is on the HTML
  tree, so one more paragraph, one lost class or one moved word counts as a difference.
- **Control.** A document with the end marker and the thread block but no start marker shows what the start marker adds.
- **Results.** No reader failed on a document. LF and CRLF agreed in every case.

### Readers

| Letter | Reader | Letter | Reader |
| --- | --- | --- | --- |
| c | `markdown-it` 14.3.3, `commonmark` preset | S | Studio (`renderMyst`) |
| d | `markdown-it`, default with HTML | w | `markdown-it-py` 4.2.0, `commonmark` |
| p | `markdown-it` with the definition, footnote, task and math plugins | x | `markdown-it-py` with tables |
| m | the same with `markdown-it-myst` | y | `markdown-it-py` with `mdit-py-plugins` 0.7.0; shows the body of a `:::` directive as code |
| A | `marked` 18.1.1 | D | MyST-Parser 5.2.0 with docutils 0.22.4 |
| B | `marked` 16.4.2 | X | Sphinx 9.1.1, a real HTML build |
| J | mystmd's `myst-parser` 1.8.1; shows grids and tabs as code | | |

**Missing.** `cmark`, `cmark-gfm`, `commonmark.js`, `micromark`/`remark`, pandoc and `sphinx-design` are not in the lock files.
In D and X, grids, cards, tabs and dropdowns are therefore simple stand-in directives. For the third run, 146 LF situations were
also built once with the real `sphinx-design` 0.8.0 on Sphinx 9.1.1, installed outside the project. It agreed with the stand-in on
every own line, and showed one thing the stand-in cannot: a warning (see question 3).

**GitHub** was asked separately, through its public rendering service with neutral sample text, LF and first word only. It is
not part of the permanent test (network). The first run was stopped by GitHub's rate limit after 535 of 715 texts; a second,
slower run of 87 texts covered the main chosen places. The third run sent 110 texts, all answered: the owner's form for
admonitions, cards, `grid-item`, tabs, dropdowns, lists, tasks, footnotes and tables, and the main unsafe places.

### First word: which readers change

"—" means that no reader changes. Letters are the readers whose page changes. "All" is all 13. *End marker alone* is the
control: a place is safe when it adds no letter to that column, S apart. "None" means there is no text line before.

| First word of | End marker alone | Own line | End of the previous line | Inline before the word |
| --- | --- | --- | --- | --- |
| Paragraph: after a blank line, under a heading, after a table, list, quote or HTML block; starting with emphasis, a link, code, math or a tag | — | — | — (glued; with a space, D X under a heading) | All (all but S when it starts with a tag) |
| Paragraph first in the document | — | — | None | All |
| Paragraph after a rule or a code block | — | — | All | All |
| Paragraph after an image | — | — | J | All |
| Line that continues a paragraph, also after a hard break | — | All | — | All |
| `##` heading | — | All | — | — |
| Setext heading (`Title`, then `===`) | — | — | — | All |
| List item, bullet or numbered: first, later, depth 1, 2 and 3 | — | D X | — (none for a list first in the document) | All |
| Loose later list item | — | J D X | — | All |
| Later paragraph of a list item | — | J | — | All |
| Line that continues a list item | — | J S D X | — | All |
| Task item, depth 1 and 2 | — | D X | — | B D X |
| Table cell with outer pipes, header cell included | — | All but c w | All but c w | — |
| Table row without outer pipes | — | All | All but c w (after the `---` row); — at the end of the header row | All |
| Quote, nested quote, later paragraph of a quote | — | — | — | All |
| List in a quote | — | D X | None | All |
| GitHub alert, right under `[!NOTE]` | — | All but S | S | All |
| GitHub alert with a title of its own | — | All but S | — | All |
| GitHub alert, after an empty `>` line | — | — | S | All |
| GitHub alert, later paragraph | — | — | — | All |
| Footnote | — | c d A B w x | — | p m J S y D X |
| Definition, or its term | — | — | — | Definition: p m J S y D X. Term: All |
| Paragraph in `<div>` or `<details>` after a blank line | — | — | — (`<details>`: S) | All |
| Untitled admonition, right under the opening line, depth 1, 2 and 3 | y | c d p m A B w x y | With a space: J S y. Glued: also D X | All |
| The same with an option line | y | c d p m A B w x y | On the opening line, with a space: J S y | All |
| Titled admonition, depth 1, 2 and 3 | y | c d p m A B w x y | y D X | All |
| Admonition body after a blank line | y | y | J S y | All |
| Later paragraph of an admonition | y | y | y | All |
| List in an admonition | y | y D X | J S y | All |
| Paragraph after an inner `:::` and a blank line | y | y | J S y D X | All |
| Paragraph right after an inner `:::`, no blank line | y | c d p m A B w x y | J S y D X | All |
| Admonition right after `:::`, no blank line | y | c d p m A B w x y | J S y (glued: also D X) | All |
| Top-level paragraph right after `:::`, no blank line | — | c d p m A B w x | J S y D X | All |
| Untitled card, second card, card in an admonition | J y | c d p m A B J w x y | J S y D X | All |
| `grid-item` | J y | c d p m A B J w x y | J y D X | All |
| Titled card | J y | c d p m A B J w x y | J y | All |
| Untitled admonition in a card | J y | c d p m A B J w x y | With a space: J S y | All |
| Tab body | J y | c d p m A B J w x y | J S y | All |
| Dropdown body | y | c d p m A B w x y | y | All but J |
| Admonition written with backticks | c d p A B w x y | c d p A B w x y | c d p A B J S w x y | All |
| Admonition title | D X | J S y D X | D X | D X |
| Card title | J y | J S y D X | J S y | J S y |
| Tab title | J S y | J S y D X | J S y D X | J S y |

**Own lines around the whole top-level block** change no reader, except in the two cases that start right after a closing
`:::` with no blank line (c d p m A B w x). This is the place for code, math, raw HTML and an image alone. For an image alone,
today's inline place changes J, which wraps the image in a paragraph.

**Middle and last words**, inline as today, change exactly the readers that the end marker alone changes.

**GitHub** agreed for the chosen places it was sent: own line, end of the previous line, whole block and inline in a table
cell. The one exception is in headings (see "Accepted limits").

### The marker in an earlier block (second run)

Where the block itself has no safe place, these places before it were measured. "Safe" means that no reader changes beyond the
end marker alone.

| Commented word | Marker place | Result |
| --- | --- | --- |
| First body word of a titled admonition, depth 1 to 3, with options or a blank line, after a paragraph, heading, list or quote, or after text of an outer admonition or card | End of that text line | Safe |
| First body word of any admonition with no text line before it | Own line before the outermost container | Safe |
| First word of an untitled admonition, of a list in one, or of the first untitled card | End of the text before the outermost container, as today | Safe |
| First word of the second untitled card or `grid-item`; of an admonition after a sibling, with or without a blank line; of a paragraph right after an inner `:::` | End of the last text of the closed sibling: `One.[S]` | Safe |
| First word of a top-level paragraph right after `:::` | The same | **Changes y** |
| List and task items, all depths, a list in a quote | End of the text line before, or own line before the whole list | Safe |
| First word of a footnote | End of the paragraph or heading before | Safe |
| First word of a footnote that follows a one-word footnote | End of that footnote | **Changes c d A B w x** (they read `[^1]: One.` as a link definition) |
| First cell of a row without outer pipes | End of the row before; for the first row, end of the header row | Safe |

### The marker alone on its line above the container (third run)

This is the owner's form. "Safe" means that no reader changes beyond the end marker alone. The letters are all the readers that
change, those of the end marker alone (y, and J for cards and tabs) included.
GitHub agreed in every safe row it was sent.

| Commented word | Marker alone on its line | Result |
| --- | --- | --- |
| First body word of an untitled or titled admonition, depth 1 to 3, with or without options, untitled in titled | Above the **outermost** container that opens with the word | Safe |
| The same | Above an **inner** container, right under another opening line, with or without an added blank line | **c d p m A B w x y**, GitHub |
| First card, titled or not, first `grid-item`, first tab; card in an admonition; admonition in a card | Above the outermost container | Safe |
| The same | Between the grid and the card, or the tab set and the tab | **c d p m A B J w x y**. With a blank line after the grid's opening line: pages the same, but a Sphinx warning |
| Dropdown | Above it | Safe |
| Admonition after text of the outer one, or after a closed sibling, nested or not, **with a blank line between** | Directly above it, inside the outer one | Safe |
| Second card, `grid-item` or tab, **with a blank line between** | Directly above it | Pages safe, but a **Sphinx warning** |
| Admonition, card, `grid-item` or tab right after `:::`, **no blank line** | Directly above it, with or without an added blank line | **c d p m A B w x y** (J too for cards and tabs), GitHub |
| Admonition right under a paragraph, **no blank line** | The same | **c d p m A B w x y**, GitHub |
| Paragraph right after an inner `:::`, no blank line | The same | **c d p m A B w x y**, GitHub |
| First item of a list, numbered list or task list, also right under a paragraph; first item of a list in an admonition or a quote | Above the list, inside the admonition or quote that holds it | Safe |
| Later item, any depth; first item of a nested list | At the start of the line | **All 13**, GitHub |
| The same | Indented, in the item before | **D X**; J too in a loose list or after a nested list. With an added blank line: all but S |
| The same | In the item itself, after its mark, the word on the next line | **D X**; J too in a loose list; a task loses its checkbox in D X |
| Later paragraph of a list item | Above it, in the item | **J** |
| Footnote after a blank line, or right under a one-word footnote | Above it | Safe |
| Footnote right under a paragraph or a longer footnote, no blank line | Above it | **c d A B w x** (GitHub is unchanged) |
| First cell of a row without outer pipes | Above the row | **All 13**, GitHub |
| The same | Above the whole table | Safe, but it means the first header cell |

**What may come before.** The safe rows for admonitions, grids, tabs, lists and footnotes were repeated after a paragraph, a table, a code block, a
rule, an image, raw HTML, a list, a quote, a closed admonition and a thread block, each with a blank line, and right under a heading
or a code block without one. All stay safe. One exception: a list "after a list" is the same list, so its first word is a later item.

### Why the marker cannot open a line of text

In CommonMark a line that starts with `<!--` begins an HTML block that takes the whole line. `[S]Inner[E] **bold** text.` gives
`Inner **bold** text.` outside any paragraph, with literal asterisks, instead of `<p>Inner <strong>bold</strong> text.</p>`. No
change in Studio's renderer can repair the page of the others.

## Decision table

| Place of the start marker | Used for the first word of |
| --- | --- |
| **Own line**, just before the word's line, with the container's prefix or indentation | Paragraph (not a continuing line); setext heading; quote, nested quote and their later paragraphs; definition and term; paragraph in `<div>` or `<details>`; alert body after an empty `>` line, or later paragraph of an alert; admonition body after a blank line; later paragraph of an admonition; paragraph after an inner `:::` and a blank line; body of an admonition written with backticks |
| **Own line above the container's opening line**, after a blank line; Studio resolves the start | First body word of an admonition, titled or not, with or without options; first card, `grid-item` or tab, titled or not; dropdown; first item of a list, numbered list or task list; footnote. Also a second admonition with a blank line before it |
| **End of the previous line, glued**, in the same block | Line that continues a paragraph, a list item or a quote (as today); alert right under `[!NOTE]` or its title: `> [!NOTE][S]` (inside the alert) |
| **End of its own title line** | Second and later **titled** card or tab, where the own line above is not safe; titled dropdown right under a paragraph with no blank line |
| **Inline before the word** | `##` heading; table cell with outer pipes; a word of an admonition, card or tab title. Also any word that does not open a line, as today |
| **Own lines around the whole block** | Code, math, raw HTML; an image alone (instead of today's inline place) |
| **Refused, as today** | Top-level paragraph right after `:::` with no blank line |
| **Not decided: question 1** | Later list and task items at every depth; first item of a nested list; later paragraph of a list item |
| **Not decided: question 2** | Block that touches the one before, with no blank line: admonition under a paragraph; admonition, untitled card or `grid-item` right after `:::`; paragraph right after an inner `:::`; footnote under a paragraph or a longer footnote |
| **Not decided: question 3** | Second and later untitled card or `grid-item` with a blank line before it |
| **Not decided: question 4** | First cell of a row without outer pipes |

**Which opening line, when containers are nested.** The marker goes above the innermost container that has a safe line above it, going outwards from
the word:

- The line above it is blank, the start of the document, a heading or the end of a code block: the marker goes there.
- The line above it is another container's opening line, option or title: Studio looks one container further out.
- It is a card, `grid-item` or tab: Studio always looks further out, to the grid or tab set, so that nothing stands between a grid and
  its cards. Sphinx warns about that.
- A list is treated in the same way, except that its marker may also stand right under the opening line of the admonition that holds it, or
  right under a paragraph.

```text
Intro.

[S]
::::{admonition} Outer title
:::{note}
Inner[E] word.
:::
::::
```

## What changes

### 1. Placement (`src/core/comments/inFilePlacement.ts`)

- `inlinePlaces()` and `attempts()` follow the decision table. The header comment that states the old rule is rewritten. An own
  line needs text after the marker (line end and prefix), which `MarkerPlace` cannot say today; `planCreate()` in
  `src/core/comments/inFileThreads.ts` writes it.
- Written source for a paragraph: `Intro.`, blank line, `<!-- COMMENT:t_x:start -->`, `Inner<!-- COMMENT:t_x:end --> text.`
- The present places stay behind the new one, in their present order, for when it fails a page check, with two exceptions. The end
  of an admonition's title line is no longer written. The end of the previous block's text is no longer written for a word
  whose row in the decision table is an own line: the planner goes on to the whole block.
- CR-652's rule applies: no marker is written on a line that holds a thread block, and no other thread is changed.
- Deleting the thread gives back the document byte for byte: a marker alone on its line is removed with its whole line, and no empty
  line or trailing space is left.
- The page checks (`plainPage()`, and the Studio page) are not relaxed. One check is added: the start that Studio resolves from
  the written source is the first selected character. A place that fails it is not used while another one passes.

### 2. The reading side: where a passage starts

One function in `src/core/comments/` resolves the start of a thread from the **source**. Everything that needs the start of the
passage uses it, so the four uses below cannot disagree. The raw position of the marker is still what deletion, repair and moves
remove or rewrite.

**The rule.** It applies when the end marker stands in text and nothing but white space follows the start marker on its line. In every
other case the passage starts where it does today; a comment on a whole block, with its end marker on a line of its own, is one of them.

1. From the marker, Studio skips what is not text of the document: blank lines, container opening lines (`:::{note}`, and the
   backtick form), their option lines, closing `:::` lines, the `---` row of a table, the marks of a list, task, quote, footnote,
   definition or alert, and other comments' markers and thread blocks.
2. **Titles.** It also skips the title on a container's opening line, unless the end marker is in that title. This holds for a marker at
   the end of a line and for a marker alone on its line. Nested titles are all skipped.
3. The passage starts at the first text or object (image, code, math, table) that remains. Text is never skipped, whatever
   container it is in.

| Source | Passage starts at |
| --- | --- |
| `[S]` / `:::{note}` / `:class: x` / `Inner[E] word.` | `Inner` |
| `[S]` / `:::{admonition} Title two` / `Inner[E] word.` | `Inner` |
| `[S]` / `:::{admonition} Title[E] two` / `Inner word.` | `Title` |
| `[S]` / `:::{admonition} Title two` / `Inner word.` / `:::` / `[E]` | The whole admonition, its title included |
| `:::{admonition} [S]Title two` / `Inner[E] word.` | `Title` |
| `[S]` / `[^1]: Inner[E] word.` | `Inner` |
| `Intro.[S]` / blank / `:::{admonition} Title two` / `Inner[E] word.` (written before this change) | `Inner` |
| `Intro.[S]` / blank / `## Title two` / blank / `Inner[E] word.` | `Title` (a heading is text) |
| `Intro.[S]` / blank / `:::{note}` / `One two.` / `:::` / blank / `:::{tip}` / `Inner[E] word.` | `One` |

**Why not "the first text of the innermost container that holds the end marker"**, as first proposed: the last row above is the file
Studio writes today for a selection from `One` to `Inner`. That rule would read it as `Inner` and lose the selected `One two.`

**Why a marker at the end of a line is not ambiguous.** A selection always starts on a visible character, so Studio never writes a
start marker after the last character of a line to mean that line. It means the text that follows.

**What a marker alone on its line before a titled container means.** The end marker decides, so the two comments cannot be confused:

- **End marker in the body:** the passage starts at the first body word. This is what Studio writes for the first body word of a
  titled admonition.
- **End marker on a line of its own after the container:** the comment is on the whole container, title included.
- **A passage that starts in the title** has its start marker in the title, on the opening line (see question 5 for an admonition).

A prototype read 150 such files: 15 container and list forms, after 5 kinds of earlier block, with and without another thread's start
marker on the next line. It found the first body word in 140. The other 10 are a marker above a table without outer pipes, where it finds the
first header cell, as rule 3 says. The same 75 forms with the end marker on a line of its own were all read as the whole block.

**Where it is used:**

- **Page highlight.** The renderer (`src/core/render/commentMarkers.ts`, `convertThreadMarkers`) puts the hidden start element
  at the resolved start, so `src/page/modules/commentPlan.ts` highlights from there. For a footnote, which the page moves to its end, the start
  element is in the footnote.
- **Thread's passage and edge grips.** `textBetween()` in `src/core/comments/inFileSource.ts` starts at the resolved start.
  Threads on the first word of an admonition or a card get `retarget: "text"`, hence their grips.
- **Move planner.** `planTextMove()` in `src/core/comments/inFileTextMove.ts` accepts a new start marker when the resolved start is the
  wanted one, instead of testing the characters between them (`START_LEAD`). A move still never widens the passage.
- Any other code that takes the text between the two markers as the passage uses the same function.

**Existing documents.** A prototype of the rule read the 890 files that today's planner writes for every pair of start and end
words in 38 sample documents:

- Every file whose marker ends a line of text is read as the words that were selected. This changes the highlight only where it was
  wrong: a title that was not selected is no longer highlighted.
- In 100 files it does not find the selected word. All of them have the marker on a line of its own before a whole block, where one
  file stands for several selections, or where text lies between.
- **In 38 of those 100, today's highlight is right and becomes shorter.** They are the selections that start at the first word of a container's title
  and end below the title. The highlight loses the title; the comment and its other words stay. See question 6.

### 3. Studio's renderer

Each new place hides the marker and highlights exactly the word. Without markers, every page renders as today.

- **GitHub alert** (`src/core/render/mystGithubAlerts.ts`, `ALERT_MARKER`): `> [!NOTE][S]` shows a plain quote today. It stays an
  alert. The alert pattern in `src/core/mapping/rawCopyScan.ts` accepts the marker too.
- **Tab** (`src/core/render/mystGridToctree.ts`): a marker at the end of the tab's title line is hidden.
- **Card and tab titles** (same file): markers in the title show as text today. They are hidden.

### 4. The permanent matrix test

- **One case list**, `test/core/comments/placementMatrix.cases.json`: every kind of block in the tables above, with the word
  positions and, for each case, the document the planner writes and the word its passage starts at.
- **JavaScript part**, `test/core/comments/placementMatrix.test.ts`, run by `just unit` and so by `just check`. It checks that the
  planner still writes the documents of the list, LF and CRLF, and that Studio reads back the selected word. It then compares the page with
  and without markers in readers c, d, p, m, A, B, J and S. It also checks the recorded result of each candidate place, so a
  parser upgrade that makes a place safe or unsafe is seen.
- **Python part**, `sphinx/tests/test_comment_placement_matrix.py`, run by `just sphinx-check`, whose command names one file today
  and gets this one too. It reads the same list and compares readers w, x, y, D and X, with one Sphinx build for all documents.
- **A difference fails the test** and prints the case, the reader and the exact page before and after. The only accepted
  differences are written in the case list, each with its reason: the end marker alone already causes it, or an accepted limit.
- Two checks do not compare pages: no planned document has a marker line between a grid and its card or a tab set and its tab (Sphinx
  warns there with the real `sphinx-design`), and two threads whose start markers stand on two lines above the same container are both read right.
- No new package enters the lock files. `marked` is there only through other packages; it is declared as a development
  dependency at the locked version 18.1.1 if the unused-dependency check requires it. 16.4.2 is read from under `mermaid`.
- Each part finishes in about a minute.

### 5. Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-045` (reading threads and markers): **a clarification**. It gives the format and the validity of the
  markers, and says nothing of where the passage starts. One scenario adds the reading rule and its example rows. The
  marker format, the identifiers and what makes a marker valid do not change.
- `SwRS-MDOKFSTUDIO-REVIEW-046` (writing a new comment): **a change**. S1 gets the decision table, and "covers exactly the selected
  text" now also holds for the cases the reading fixes. S4 is kept for other readers' pages and names the matrix test. S7
  (markers render hidden) covers the new places. S2 lists the accepted limits and drops those that no longer hold.
- `SwRS-MDOKFSTUDIO-REVIEW-049` (thread moved from a comments file), `-064` and `-082` (what can be moved, grips) and `-083` (moved
  edge) use the same planner or start: correct any sentence the new rules make false.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 6. CFM specification: version 0.2

The rule in CONTRIBUTING.md ("The CFM specification") is that a changed rule of a published version makes a new version. CFM 0.1 is
published: it is in tag `v1.18.0`, in the changelog and in the 1.18.0 release notes. 0.2 is needed because the **placement** rule
changes, not because of the reading. The reading is a clarification, and there is no new marker form.

- `docs/cfm/0.2/` is added (`index.md`, `files/`, `_schema/`) with the new text for "Where the markers go", examples of the new
  places, and `test/core/render/cfm-spec-examples/0.2.json`. `docs/cfm/0.1/` is not changed here.
- 0.2 states that a line never starts with the start marker followed by text, and why.
- 0.2 adds the clarification: a start marker at the end of a line, or alone on its line, means that the passage starts at the next text.
  Container opening, option, title and closing lines in between are not part of it. The title is part of it only when the end marker is in the
  title, or on a line of its own after the container.
- `test/site/cfmSource.ts` names "Where CFM 0.1 differs from GFM" as a fixed heading: it accepts each version.
- The published page at `cfm/` shows 0.2, as the owner expects.

### 7. Other texts that state the old rule

`docs/user/review-comments.md` (from "The markers go exactly around the selected text"),
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` and its `references/examples.md`. The skill also forbids a marker after
`> [!NOTE]`: that sentence changes. Its rule for `:::{note}` stays, since the matrix confirms it.

## Accepted limits

They are recorded in requirement 046 S2.

- **GitHub headings.** With any comment in a heading, today's included, GitHub drops a space in the hidden label of the heading's
  link: `aria-label="Permalink: Inner bold…"` becomes `"Permalink: Innerbold…"`. The end marker alone causes it. The visible
  heading and the link are the same.
- **Directive bodies shown as code.** Readers that show a `:::` body as code show any marker in it, the end marker of any comment
  included, already today.
- **Titles.** Sphinx and MyST-Parser build a class name from an admonition's title, so a comment in the title changes that class.
  The visible page is the same.
- **A marker in the neighbouring text.** Where a marker stands at the end of another block's text (only if questions 1 to 4 keep it), deleting
  that text by hand also deletes the start of the thread. This cost was accepted earlier and is already true today.
- **Top-level paragraph right after `:::`.** Every place changes a reader. The comment stays refused; a blank line makes it possible.
- **Block right after a sibling with no text, no blank line between.** When the block before holds only an image, code or a table, no text
  line can carry the marker and an own line is not safe. The marker goes on its own line before the whole block, and the highlight includes
  what lies between, as today. With a blank line, the own line is used and the highlight is exact.

## What does not change

- The thread block stays below the top-level block.
- Threads already in a document are not rewritten or moved. The old places are still read, with the start resolved as above. The one
  highlight that gets shorter than the selection is the subject of question 6.
- The end marker's place, and the place of any word that does not open a line, outside titles.
- A comment on a whole block, image or code.
- No setting, command, message or card is added.

## Out of scope

- Repairing threads saved with the old placement.
- A comment refused because its thread block has no place, such as any word of an admonition followed by `:::{tip}` on the
  very next line.
- The other known limits listed in `SwRS-MDOKFSTUDIO-REVIEW-046` S2.
- Adding a parser that is not in the lock files.

## Evidence

1. **Reproduction first.** Core tests in `test/core/comments/inFilePlacement.test.ts` for each row of the reproduction tables that
   this change fixes, LF and CRLF, shown failing before the fix. Each checks the written text, the resolved start and both
   unchanged pages.
2. **Reading.** Tests of the resolver for each row of its table, with the end marker in the title, in the body and after the container,
   and with another thread's marker or block between the marker and the text. One test plans every pair of words in the sample documents and checks that each
   file with the marker at the end of a line reads back as the selected words.
3. **Matrix.** Both parts of the permanent test pass. The report shows that they fail when one place is changed to an unsafe one
   (for example an own line under `:::{note}`), with the message printed.
4. **GitHub.** The final places are sent once to GitHub's renderer with neutral text, one request at a time, tabs, dropdowns,
   `grid-item` and the own line above each kind of container included. The result is in the report.
5. **Highlight in Chromium.** In `test/page/commentInContainerInChromium.test.ts`, the marks are exactly the selected word for a plain
   paragraph, a quote, an alert, a heading, a list item, a task item, a nested admonition, a titled admonition, the first card, a titled card's
   body, a tab's body and a word of each kind of title. The nested admonition and the card show both grips.
6. **Moves.** In `test/core/comments/inFileTextMove.test.ts`, an edge moved to and from the first word of a nested admonition gives the
   wanted passage and never a wider one.
7. **Rendering.** Tests in `test/core/render/commentMarkers.test.ts` for each renderer change, with the alert and any generated title
   kept.
8. **Real Studio window, before and after.** Select the first word on the page and comment, for: a paragraph after a paragraph, an
   admonition in an admonition, an admonition in a card, a titled admonition, a list item, an alert, and both kinds of title.
   Report the saved source, the highlighted text and the grips. No image shows the username or the home folder.
9. **Deletion.** For each new place, deleting the thread restores the original document.
10. **Existing tests.** An assertion changes only when it states the old place or the old start. The report lists each one with its reason.
11. **Gates.** `just check` and `just preflight` pass. The real VS Code jobs pass on the branch
    (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Questions for the Chief of Staff

For the words of questions 1 to 4 the marker alone on its line changes a page or adds a warning. Until each is answered, its row in the
decision table is not decided and must not be built. Pages are the measured ones, LF and CRLF alike; `…` stands for the rest of the
sentence, and nothing else is shortened.

In questions 1 to 4, "glued" is the end of the text line before, the place the owner refused. No reader's page changes with it, and Studio still highlights
only the selected word.

### Question 1: later list items, nested lists, later paragraphs of an item

**A. Glued:** `- one[S]`, then `- Inner[E] …`. No reader changes.

**B. Alone on its line, indented in the item before.** GitHub does not change. MyST-Parser and Sphinx do, and mystmd in some cases:

```text
- one
  [S]
- Inner[E] …
```

```text
MyST-Parser, Sphinx
before  <ul class="simple"><li><p>one</p></li><li><p>Inner …</p></li></ul>
after   <ul><li><p>one</p></li><li><p>Inner …</p></li></ul>
```

Sphinx's basic theme uses the class `simple` to remove the space between items, so the list may look looser. A numbered or task list loses the same
class. For the first item of a nested list, the class moves from the outer list to the inner one:

```text
MyST-Parser, Sphinx
before  <ul class="simple"><li><p>one</p><ul><li><p>Inner …</p></li></ul></li></ul>
after   <ul><li><p>one</p><ul class="simple"><li><p>Inner …</p></li></ul></li></ul>
```

mystmd adds an empty paragraph when a blank line separates the items, or when the item before ends with a nested list:

```text
mystmd, blank line between the items
before  <ul><li><p>one</p></li><li><p>Inner …</p></li></ul>
after   <ul><li><p>one</p><p></p></li><li><p>Inner …</p></li></ul>
```

For a later paragraph of an item, only mystmd changes:

```text
mystmd
before  <ul><li><p>one</p><p>Inner …</p></li></ul>
after   <ul><li><p>one</p><p></p><p>Inner …</p></li></ul>
```

**C. Alone on its line, at the start of the line.** All 13 readers and GitHub cut the list in two:

```text
GitHub's family of readers
before  <ul><li>one</li><li>Inner …</li></ul>
after   <ul><li>one</li></ul><ul><li>Inner …</li></ul>
```

*Recommendation: A,* the only place that changes no page. If the owner still refuses it, B.

### Question 2: a block that touches the one before, with no blank line

Here GitHub and the readers without directives show `:::` as text of one paragraph, and an own line cuts that paragraph in two. The readers are
c d p m A B w x and GitHub.

```text
Admonition right under a paragraph
before  <p>Intro. :::{note} Inner … :::</p>
after   <p>Intro.</p><p>:::{note} Inner … :::</p>

Admonition right after a closed one
before  <p>:::{tip} One. ::: :::{note} Inner … :::</p>
after   <p>:::{tip} One. :::</p><p>:::{note} Inner … :::</p>

Second card (grid-item: the same)
before  <p>::::{grid} 2 :::{grid-item-card} One. ::: :::{grid-item-card} Inner … ::: ::::</p>
after   <p>::::{grid} 2 :::{grid-item-card} One. :::</p><p>:::{grid-item-card} Inner … ::: ::::</p>

Paragraph right after an inner :::
before  <p>::::{note} :::{tip} One. ::: Inner … ::::</p>
after   <p>::::{note} :::{tip} One. :::</p><p>Inner … ::::</p>
```

A footnote is cut only in c d A B w x, which do not know footnotes. GitHub does not change:

```text
Footnote right under a paragraph
before  <p>Text[^1]. [^1]: Inner …</p>
after   <p>Text[^1].</p><p>[^1]: Inner …</p>

Footnote right under a longer footnote
before  <p>[^1]: One two three. [^2]: Inner …</p>
after   <p>[^1]: One two three.</p><p>[^2]: Inner …</p>
```

- **A. Glued:** `Intro.[S]` or `One.[S]`. No reader changes.
- **B. Refuse the comment,** and say that a blank line makes it possible.
- **C. Accept the cut paragraph.**

*Recommendation: A, only for these blocks.* As soon as the author leaves a blank line, a new comment uses the owner's form.

### Question 3: second and later untitled card or `grid-item`, with a blank line before it

```text
:::{grid-item-card}
One.
:::

[S]
:::{grid-item-card}
Inner[E] …
:::
```

No page changes, in the 13 readers, GitHub and the real `sphinx-design`. But Sphinx prints a new warning, which fails a build run with `-W`:

```text
WARNING: All children of a 'grid-row' should be 'grid-item' [design.grid]
```

- **A. Glued:** `One.[S]` in the first card. No page change and no warning.
- **B. The own line,** with the warning.

*Recommendation: A.* A titled card or a tab has no such question: its marker goes at the end of its own title.

### Question 4: first cell of a table row without outer pipes

An own line above the row ends the table, in every reader that shows tables and on GitHub:

```text
before  <table><thead><tr><th>A</th><th>B</th></tr></thead><tbody><tr><td>Inner …</td><td>y</td></tr></tbody></table>
after   <table><thead><tr><th>A</th><th>B</th></tr></thead></table><p>Inner … | y</p>
```

An own line above the whole table is safe, but it means the first header cell.

- **A. Glued** to the end of the row before, or of the header row. No reader changes.
- **B. Refuse the comment.**

*Recommendation: A.* A row with outer pipes has no such question.

### Question 5: a selection from an admonition's title into its body

The marker must be in the title, since a marker above the admonition now means the body:

```text
:::{admonition} [S]Title two
Inner[E] …
:::
```

The visible page is the same everywhere. MyST-Parser and Sphinx build a class from the title, and it changes:

```text
MyST-Parser
before  class="admonition admonition-title-two"
after   class="admonition admonition-comment-t-1-start-title-two"

Sphinx
before  class="admonition-title-two admonition"
after   class="admonition-comment-t-1-start-title-two admonition"
```

- **A. Accept it.** The same change is already accepted for a comment on a word of a title.
- **B. Widen the comment to the whole admonition.** No reader changes, but the highlight is larger than the selection.

*Recommendation: A.* For cards, tabs and dropdowns the marker in the title changes no reader, so there is no question.

### Question 6: existing comments from a title into the body

Up to 1.18.0, Studio writes this file for a selection from `Title` to `Inner`:

```text
[S]
:::{admonition} Title two
Inner[E] word.
:::
```

It is exactly the owner's form for a comment on `Inner` alone, and nothing in the file tells its age. One reading must be chosen:

- **A. The passage starts at `Inner`.** Existing comments of this kind stay, with the same end, but their highlight no longer covers the title
  (38 of the 890 files measured).
- **B. The passage starts at `Title`,** as chosen earlier for documents with no text before the admonition. Then a comment on the first body word of any
  titled admonition highlights the title too.

*Recommendation: A.* It is the only way to use the owner's form for a titled admonition. The reading rule in this specification is written for A, and
answer B would change it.
