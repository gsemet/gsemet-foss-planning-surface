# Place a first-word comment inside its own block

Short name: `nested-first-word`. Destination: running batch batch-16. Priority: P1.
Order: after CR-652 (`consecutive-comments-orphan-existing-thread`), before `edge-to-block-start`.

## Goal

A reader who comments on the first word of a block gets a thread that starts in that block. Today the start marker is
written at the end of the text before it: in the previous paragraph, or outside the admonition or the card, often
outside the outermost one. In several cases the highlight also covers text the reader did not select.

After this change the start marker is in the word's own block wherever a place exists that leaves the page of **every
measured Markdown reader** unchanged. Studio's own renderer may change to allow it. A permanent test compares the readers,
so a place that changes one of them cannot ship.

**The main case still needs an answer.** For the first word of an untitled admonition right under its opening line, of a
list item, or of an untitled card, no place *before* the word is safe in every reader. A marker *after* the word is
(question 1).

**Is the plain paragraph the same defect? Yes.** The same rule in the same code writes `Intro.[S]`, a blank line, then
`Inner[E] text.` The scope is therefore every block whose first word opens a line. For a plain paragraph the highlight is
already right and only the marker's place is wrong.

In this document `[S]` and `[E]` are the start and end markers, `<!-- COMMENT:t_x:start -->` and
`<!-- COMMENT:t_x:end -->`.

## The owner's decisions this follows

- Other readers' pages do not change: no extra paragraph, no moved text, no broken Markdown. Studio's rendering may change.
- GitHub alerts are included.
- A new CFM version if 0.1 is published.
- A line never starts with the start marker followed by text. This replaces the first form of answer 1 ("inline, right
  before the word") at the start of a line, because that form breaks every reader. It stays for words that do not open a line.
- A line that holds only the start marker is used where the measures show no change.
- The placement follows only from the measures. A place that changes one reader's output for a kind of block is not used for
  it. Where no place is safe, it is a question.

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

### The highlight is wrong too

| Commented word | Text between the markers today |
| --- | --- |
| First word of an admonition that follows a closed sibling admonition | `One. Inner`: the sibling's text is included |
| First word of the second untitled card of a grid | `One. Inner`: the first card's text is included |
| First word of a paragraph right after an inner admonition closes, no blank line | `One. Inner` |
| First body word of a titled card | The card title and the word |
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

This is a specified rule, not a slip: `SwRS-MDOKFSTUDIO-REVIEW-046` S1 and CFM 0.1 ("when the passage opens a line, the start
marker goes at the end of the line before"). Both change with the code.

## The differential matrix

### Method

- **Documents.** 102 kinds of block and first-word situation; the first, a middle and the last word of each; every candidate
  place; LF and CRLF. That is 3,562 documents, plus 194 for the place after the word.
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
In D and X, grids, cards, tabs and dropdowns are therefore simple stand-in directives, not the real `sphinx-design`.

**GitHub** was asked separately, through its public rendering service with neutral sample text, LF and first word only. It is
not part of the permanent test (network). The first run was stopped by GitHub's rate limit after 535 of 715 texts; a second,
slower run of 87 texts covered the main chosen places. Tabs, dropdowns and `grid-item` were not sent.

### First word: which readers change

"—" means that no reader changes. Letters are the readers whose page changes. "All" is all 13. *End marker alone* is the
control: a start marker cannot do better than that column. "None" means there is no text line before.

| First word of | End marker alone | Own line | End of the previous line | Inline before the word | After the word, readers other than Studio |
| --- | --- | --- | --- | --- | --- |
| Paragraph: after a blank line, under a heading, after a table, list, quote or HTML block; starting with emphasis, a link, code, math or a tag | — | — | — (glued; with a space, D X under a heading) | All (all but S when it starts with a tag) | — |
| Paragraph first in the document | — | — | None | All | — |
| Paragraph after a rule or a code block | — | — | All | All | — |
| Paragraph after an image | — | — | J | All | — |
| Line that continues a paragraph, also after a hard break | — | All | — | All | — |
| `##` heading | — | All | — | — | — |
| Setext heading (`Title`, then `===`) | — | — | — | All | — |
| List item, bullet or numbered: first, later, depth 1, 2 and 3 | — | D X | — (none for a list first in the document) | All | — |
| Loose later list item | — | J D X | — | All | — |
| Later paragraph of a list item | — | J | — | All | — |
| Line that continues a list item | — | J S D X | — | All | — |
| Task item, depth 1 and 2 | — | D X | — | B D X | — |
| Table cell with outer pipes, header cell included | — | All but c w | All but c w | — | — |
| Table row without outer pipes | — | All | All but c w (after the `---` row); — at the end of the header row | All | — |
| Quote, nested quote, later paragraph of a quote | — | — | — | All | — |
| List in a quote | — | D X | None | All | — |
| GitHub alert, right under `[!NOTE]` | — | All but S | S | All | — |
| GitHub alert with a title of its own | — | All but S | — | All | — |
| GitHub alert, after an empty `>` line | — | — | S | All | — |
| GitHub alert, later paragraph | — | — | — | All | — |
| Footnote | — | c d A B w x | — | p m J S y D X | — |
| Definition, or its term | — | — | — | Definition: p m J S y D X. Term: All | — |
| Paragraph in `<div>` or `<details>` after a blank line | — | — | — (`<details>`: S) | All | — |
| Untitled admonition, right under the opening line, depth 1, 2 and 3 | y | c d p m A B w x y | With a space: J S y. Glued: also D X | All | y |
| The same with an option line | y | c d p m A B w x y | On the opening line, with a space: J S y | All | y |
| Titled admonition, depth 1, 2 and 3 | y | c d p m A B w x y | y D X | All | y |
| Admonition body after a blank line | y | y | J S y | All | y |
| Later paragraph of an admonition | y | y | y | All | y |
| List in an admonition | y | y D X | J S y | All | y |
| Paragraph after an inner `:::` and a blank line | y | y | J S y D X | All | y |
| Paragraph right after an inner `:::`, no blank line | y | c d p m A B w x y | J S y D X | All | y |
| Admonition right after `:::`, no blank line | y | c d p m A B w x y | J S y (glued: also D X) | All | y |
| Top-level paragraph right after `:::`, no blank line | — | c d p m A B w x | J S y D X | All | — |
| Untitled card, second card, card in an admonition | J y | c d p m A B J w x y | J S y D X | All | J y |
| `grid-item` | J y | c d p m A B J w x y | J y D X | All | J y |
| Titled card | J y | c d p m A B J w x y | J y | All | J y |
| Untitled admonition in a card | J y | c d p m A B J w x y | With a space: J S y | All | J y |
| Tab body | J y | c d p m A B J w x y | J S y | All | J y |
| Dropdown body | y | c d p m A B w x y | y | All but J | y |
| Admonition written with backticks | c d p A B w x y | c d p A B w x y | c d p A B J S w x y | All | c d p A B w x y |
| Admonition title | D X | J S y D X | D X | D X | D X |
| Card title | J y | J S y D X | J S y | J S y | J y |
| Tab title | J S y | J S y D X | J S y D X | J S y | J y |

For Studio the last column always changes today: it does not know this form and shows the marker as a comment badge.

**Own lines around the whole top-level block** change no reader, except in the two cases that start right after a closing
`:::` with no blank line (c d p m A B w x). This is the place for code, math, raw HTML and an image alone. For an image alone,
today's inline place changes J, which wraps the image in a paragraph.

**Middle and last words**, inline as today, change exactly the readers that the end marker alone changes.

**GitHub** agreed for the chosen places it was sent: own line, end of the previous line, whole block and inline in a table
cell. There is one exception, in headings (question 4).

### Why the marker cannot open a line of text

In CommonMark a line that starts with `<!--` begins an HTML block that takes the whole line. `[S]Inner[E] **bold** text.` gives
`Inner **bold** text.` outside any paragraph, with literal asterisks, instead of `<p>Inner <strong>bold</strong> text.</p>`. No
change in Studio's renderer can repair the page of the others.

## Decision table

| Place of the start marker | Used for the first word of |
| --- | --- |
| **Own line**, just before the word's line, with the container's prefix or indentation | Paragraph (not a continuing line); setext heading; quote, nested quote and their later paragraphs; definition and term; paragraph in `<div>` or `<details>`; alert body after an empty `>` line, or later paragraph of an alert |
| **Own line**, if question 2 is answered yes | Admonition body after a blank line; later paragraph of an admonition; paragraph after an inner `:::` and a blank line; body of an admonition written with backticks |
| **End of the previous line, glued** | Line that continues a paragraph, a list item or a quote (same block, as today); alert right under `[!NOTE]` or its title: `> [!NOTE][S]` (inside the alert) |
| **End of the title line**, if question 2 is answered yes | Titled card, tab and dropdown bodies |
| **Inline before the word** | `##` heading; table cell with outer pipes. Also any word that does not open a line, as today |
| **Own lines around the whole block** | Code, math, raw HTML; an image alone (instead of today's inline place) |
| **No safe place before the word in its own block: question 1** | List item at every depth, and its later paragraphs; task item; footnote; table row without outer pipes; untitled admonition right under its opening line, with or without options; titled admonition; list in a quote or an admonition; untitled card, second card, `grid-item`; whatever follows `:::` with no blank line |
| **Question 3** | Titles of admonitions, cards and tabs |

Until a question is answered, its cases keep today's place.

## What changes

### 1. Placement (`src/core/comments/inFilePlacement.ts`)

- `inlinePlaces()` and `attempts()` follow the decision table. The header comment that states the old rule is rewritten. An own
  line needs text after the marker (line end and prefix), which `MarkerPlace` cannot say today; `planCreate()` in
  `src/core/comments/inFileThreads.ts` writes it.
- Written source for a paragraph: `Intro.`, blank line, `<!-- COMMENT:t_x:start -->`, `Inner<!-- COMMENT:t_x:end --> text.`
- The present places stay behind the new one, in their present order, for when it fails a page check.
- CR-652's rule applies: no marker is written on a line that holds a thread block, and no other thread is changed.
- Deleting the thread gives back the document byte for byte: no empty line or trailing space is left.
- The page checks (`plainPage()`, and the Studio page) are not relaxed.

### 2. Studio's renderer

Each new place hides the marker and highlights exactly the word. Without markers, every page renders as today.

- **GitHub alert** (`src/core/render/mystGithubAlerts.ts`, `ALERT_MARKER`): `> [!NOTE][S]` shows a plain quote today. It stays an
  alert. The alert pattern in `src/core/mapping/rawCopyScan.ts` accepts the marker too.
- **Tab** (`src/core/render/mystGridToctree.ts`), if question 2 is yes: a marker at the end of the tab's title line is hidden.
- **Card and tab titles** (same file), if question 3 is yes: markers in the title show as text today. They are hidden.

### 3. The marker after the word, if question 1 is answered yes

- A second form of the start marker, written right after the first word (or after the whole construct when the text starts
  with emphasis, a link, code or math). It means "the passage starts at the beginning of this line's text".
- `src/core/comments/inFileFormat.ts` (`MARKER_BODY`, `MARKERS`) reads and writes it, `src/core/render/commentMarkers.ts`
  (`convertThreadMarkers`) hides it and starts the highlight at the beginning of the text. Repair, move and delete handle it.
- The measures used the trial spelling `<!-- COMMENT:t_1:start back=1 -->`. The permanent test measures the final one.

### 4. The permanent matrix test

- **One case list**, `test/core/comments/placementMatrix.cases.json`: every kind of block in the table above, with the word
  positions and, for each case, the document the planner writes.
- **JavaScript part**, `test/core/comments/placementMatrix.test.ts`, run by `just unit` and so by `just check`. It checks that the
  planner still writes the documents of the list, LF and CRLF, then compares the page with and without markers in readers
  c, d, p, m, A, B, J and S. It also checks the recorded result of each candidate place, so a parser upgrade that makes a place
  safe or unsafe is seen.
- **Python part**, `sphinx/tests/test_comment_placement_matrix.py`, run by `just sphinx-check`, whose command names one file today
  and gets this one too. It reads the same list and compares readers w, x, y, D and X, with one Sphinx build for all documents.
- **A difference fails the test** and prints the case, the reader and the exact page before and after. The only accepted
  differences are written in the case list, each with its reason and the question that allowed it.
- No new package enters the lock files. `marked` is there only through other packages; it is declared as a development
  dependency at the locked version 18.1.1 if the unused-dependency check requires it. 16.4.2 is read from under `mermaid`.
- Each part finishes in about a minute.

### 5. Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-046`: S1 gets the decision table and the highlight. S4 is kept for other readers' pages and names the
  matrix test. S7 (markers render hidden) covers the new places. S2 lists the limits the answers accept.
- `SwRS-MDOKFSTUDIO-REVIEW-049` (thread moved from a comments file) and `-083` (moved edge of a thread) use the same planner:
  correct any sentence the new rule makes false.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 6. CFM specification: version 0.2

The rule in CONTRIBUTING.md ("The CFM specification") is that a changed rule of a published version makes a new version. CFM 0.1 is
published: it is in tag `v1.18.0`, in the changelog and in the 1.18.0 release notes. So:

- `docs/cfm/0.2/` is added (`index.md`, `files/`, `_schema/`) with the new text for "Where the markers go", examples of the new
  places, and `test/core/render/cfm-spec-examples/0.2.json`. `docs/cfm/0.1/` stays as it is.
- 0.2 states that a line never starts with the start marker followed by text, and why.
- `test/site/cfmSource.ts` names "Where CFM 0.1 differs from GFM" as a fixed heading: it accepts each version.
- The published page at `cfm/` shows 0.2, as the owner expects.

### 7. Other texts that state the old rule

`docs/user/review-comments.md` (from "The markers go exactly around the selected text"),
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` and its `references/examples.md`. The skill also forbids a marker after
`> [!NOTE]`: that sentence changes. Its rule for `:::{note}` stays, since the matrix confirms it.

## What does not change

- The thread block stays below the top-level block.
- Threads already in a document are not rewritten or moved, and the old places are still read.
- The end marker's place, and the place of any word that does not open a line, outside titles.
- No setting, command, message or card is added.

## Out of scope

- Repairing threads saved with the old placement.
- The other known limits listed in `SwRS-MDOKFSTUDIO-REVIEW-046` S2.
- Adding a parser that is not in the lock files.

## Evidence

1. **Reproduction first.** Core tests in `test/core/comments/inFilePlacement.test.ts` for each row of the reproduction tables that
   this change fixes, LF and CRLF, shown failing before the fix. Each checks the written text, the block that holds the start
   marker, and both unchanged pages.
2. **Matrix.** Both parts of the permanent test pass. The report shows that they fail when one place is changed to an unsafe one
   (for example an own line under `:::{note}`), with the message printed.
3. **GitHub.** The final places are sent once to GitHub's renderer with neutral text, one request at a time, tabs, dropdowns and
   `grid-item` included. The result is in the report.
4. **Highlight in Chromium.** In `test/page/commentInContainerInChromium.test.ts`, the marks are exactly the selected word for a plain
   paragraph, a quote, an alert, a heading, and each case the answers add (list item, task item, nested admonition, second
   card, titled card's body, titles).
5. **Rendering.** Tests in `test/core/render/commentMarkers.test.ts` for each renderer change, with the alert and any generated title
   kept.
6. **Real Studio window, before and after.** Select the first word on the page and comment, for: a paragraph after a paragraph, an
   admonition in an admonition, an admonition in a card, the second card, a list item, an alert, and both kinds of title.
   Report the saved source and the highlighted text. No image shows the username or the home folder.
7. **Deletion.** For each new place, deleting the thread restores the original document.
8. **Existing tests.** An assertion changes only when it states the old place. The report lists each one with its reason.
9. **Gates.** `just check` and `just preflight` pass. The real VS Code jobs pass on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Questions for the Chief of Staff

"Before" is the page without the comment, "after" the page with it.

1. **May the start marker go after the first word when no place before it is safe?** This decides the case that started this
   request.
   - Untitled admonition, `:::{note} [S]`, mystmd gets an empty title:
     - Before: `<p class="admonition-title">Note</p><p>Inner…</p>`
     - After: `<p class="admonition-title">Note</p><p class="admonition-title"></p><p>Inner…</p>`
   - Untitled admonition, own line, all plain readers and GitHub get one more paragraph:
     - Before: `<p>:::{note} Inner <strong>bold</strong>… :::</p>`
     - After: `<p>:::{note}</p><p>Inner <strong>bold</strong>… :::</p>`
   - Titled admonition, end of the title line, which is **today's place**, Sphinx and MyST-Parser:
     - Before: `<div class="admonition-title admonition">`
     - After: `<div class="admonition-title-comment-t-1-start admonition">`
   - Untitled card, `:::{grid-item-card} [S]`, Sphinx (stand-in directive):
     - Before: `<div class="grid-item-card…"><p>Inner…`
     - After: `<div class="grid-item-card…"><p class="title"></p><p>Inner…`
   - List item, own line, Sphinx and MyST-Parser (GitHub is unchanged):
     - Before: `<ul class="simple">`
     - After: `<ul>`
   - Loose list item, own line, mystmd:
     - Before: `<li><p>Inner…`
     - After: `<li><p></p><p>Inner…`
   - Task item, inline, Sphinx and MyST-Parser:
     - Before: `<li class="task-list-item"><p><input…>Inner <strong>bold</strong>…`
     - After: `<li class="task-list-item">Inner **bold**…`
   - Right after an inner `:::`, own line, all plain readers and GitHub:
     - Before: `<p>…One. ::: Inner <strong>bold</strong>… ::::</p>`
     - After: `<p>…One. :::</p><p>Inner <strong>bold</strong>… ::::</p>`

   The options:
   - **(a) A marker after the word**, `Inner[S'][E] text.`, for the "question 1" row of the decision table. No reader other than
     Studio changes beyond what the end marker already does, and the marker is in the word's block. It also fixes the wrong highlights and
     the two refused comments. Cost: a new marker form in CFM 0.2, and an older Studio shows it as a comment badge and does
     not find the start of the thread.
   - **(b) Today's place** for that row. Pages stay as today, but the nested admonition, the untitled card and the list item are
     not fixed, wrong highlights included.
   - **(c) Accept some of the changes above.** The mildest is the `simple` class, which some Sphinx themes use for tight lists.

   *Recommendation: (a).*
2. **Do readers that show a directive's body as code count?** `markdown-it-py` with its colon-fence plugin shows every `:::` body
   as code, mystmd does so for grids and tabs, and all plain readers and GitHub do for directives written with backticks. There any marker is
   visible, the end marker of any comment included, already today:
   - Before: `<pre><code>Inner **bold**…</code></pre>`
   - After, end marker alone: `<pre><code>Inner<!-- COMMENT:t_1:end --> **bold**…</code></pre>`

   Taken strictly, only markers around the whole top-level block would be allowed there.
   *Recommendation: a place is refused only when it changes a reader that the end marker alone leaves unchanged.*
3. **May a comment on a word of a title go around that word?** Today it highlights the whole admonition, grid or tab set, and that
   is the only place that changes no reader.
   - Admonition title, Sphinx and MyST-Parser build a class name from the title; the visible page is the same:
     - Before: `<div class="admonition-inner-bold-and-mid-then-last admonition">`
     - After: `<div class="admonition-comment-t-1-start-inner-comment-t-1-end-bold-and-mid-then-last admonition">`
   - Card and tab titles change only the readers of question 2, for example mystmd:
     - Before: `<pre><code>:::{grid-item-card} Inner **bold**…`
     - After: `<pre><code>:::{grid-item-card} <!-- COMMENT:t_1:start -->Inner<!-- COMMENT:t_1:end --> **bold**…`

   *Recommendation: yes for the three kinds of title.*
4. **Is this GitHub difference in headings an accepted limit?** With any comment in a heading, today's included, GitHub drops a
   space in the hidden label of the heading's link. The end marker alone causes it. The visible heading and the link are the same.
   - Before: `aria-label="Permalink: Inner bold and mid then last."`
   - After: `aria-label="Permalink: Innerbold and mid then last."`

   *Recommendation: yes, recorded in requirement 046 S2.*
5. **CR-652 and CFM.** CR-652's specification recommends a clarifying sentence in CFM 0.1 with no new version, and this change adds
   0.2. *Recommendation: CR-652 keeps its choice, and 0.2 starts from the 0.1 text as CR-652 leaves it.*
