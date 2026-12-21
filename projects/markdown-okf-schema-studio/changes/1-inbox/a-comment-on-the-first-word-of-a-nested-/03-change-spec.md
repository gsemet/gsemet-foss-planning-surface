# Place a first-word comment inside its own block

Short name: `nested-first-word`. Destination: running batch batch-16. Priority: P1.
Order: after CR-652 (`consecutive-comments-orphan-existing-thread`), before `edge-to-block-start`.

## Goal

A reader who comments on the first word of a block gets a thread that starts in that block. Today the start
marker is written at the end of the text before: in the previous paragraph, or outside the admonition or the card,
often outside the outermost one. In several cases the highlight also covers text the reader did not select.

After this change the start marker is in the word's own block, for a plain paragraph as for an admonition or a
card at any depth, wherever a place exists that keeps the page of other Markdown readers (GitHub and the like).
Studio's own renderer may change to allow it. The cases with no such place are in the questions.

**Is the plain paragraph the same defect? Yes.** The same rule in the same code writes `Intro.[S]`, a blank line,
then `Inner[E] text.` The scope is therefore every block whose first word opens a line. One difference: for a
plain paragraph the highlight is already right and only the marker's place is wrong. In some containers the
highlight is wrong too.

In this document `[S]` and `[E]` are the start and end markers, `<!-- COMMENT:t_x:start -->` and
`<!-- COMMENT:t_x:end -->`.

## Reproduction

The planner (`planNewThread` in `src/core/comments/inFilePlacement.ts`) and the renderer (`renderMyst`) were run on
`main` at `66d7ea18`, with the selection given as source offsets.

Not done yet: a real Studio window, and a selection made on the page. The first round does both before it
changes code (see "Evidence").

### The start marker leaves the block, the highlight is right

| First word of | Where the start marker goes today |
| --- | --- |
| A paragraph after a paragraph | End of the previous paragraph: `Intro.[S]` |
| A paragraph right under a heading | End of the heading: `# H[S]` |
| A list item after another item | End of the previous item: `- one[S]` |
| The first list item, or a quote | End of the paragraph before the list or the quote |
| The second paragraph of a quote | End of the quote's first paragraph: `> One[S]` |
| A task item (`- [ ] Inner`) | A line before the whole list |
| An untitled admonition after a paragraph | End of that paragraph, outside: `Intro.[S]` |
| An untitled admonition in an admonition, after text of the outer one | End of the outer text |
| The same, with an option line (`:class: x`) or a blank line after the opening line | The same |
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
| **Any** word of an admonition title, nested or not | The whole outermost admonition |
| **Any** word of a card title | The whole grid |

### Cause

- `inlinePlaces()` never writes a start marker at the beginning of a line of text, and that is right (next section).
  But it always falls back to the end of the previous text line, whichever block that line belongs to. When that
  line opens a container, its `while (opening)` loop climbs out of every nested opening.
- When the previous line is a closing fence, or there is no text before, the inline place fails the page
  checks, and `attempts()` widens the start to the top-level block.
- A word of a title gets no inline place, so both ends widen to the top-level block.
- The renderer shows thread markers in a card title as text.

This is a specified rule, not a slip: `SwRS-MDOKFSTUDIO-REVIEW-046` S1 and CFM 0.1 ("when the passage opens a line, the
start marker goes at the end of the line before"). Both change with the code.

## The three possible places, measured

### Why the marker cannot open a line of text

The first answer to question 1 asked for the marker inline, right before the word, also at the start of a line. In
CommonMark a line that starts with `<!--` begins an HTML block (type 2) that takes the whole line. Measured with the
repository's `markdown-it` (`commonmark` preset, and default with HTML on):

| Source | Page without the marker | Page with it |
| --- | --- | --- |
| `[S]Inner[E] **bold** text.` as a paragraph | `<p>Inner <strong>bold</strong> text.</p>` | `Inner **bold** text.` outside any paragraph, with literal asterisks |
| The same as the first body line of `:::{tip}` | one paragraph with the fence lines and the text | `<p>:::{tip}</p>`, then `Inner **bold** text.` raw, then `<p>:::</p>` |

GitHub's own renderer gives the same broken result, and a GitHub alert becomes a plain quote that shows `[!NOTE]`.
Sphinx (`myst-parser`) and Studio break the line too. No change in Studio's renderer can repair the page of the
others. The owner's steer of 2026-12-21 therefore replaces that form: **a line never starts with the start marker
followed by text.**

### What was compared

"Plain reader" is `markdown-it` in both modes above. It was run with LF; an earlier run of the same cases, except the
last four rows marked †, also gave the same result with CRLF. "GitHub" is GitHub's own Markdown renderer and "Sphinx" is
`myst-parser` with docutils, both with LF only; grids and the † rows were not run there. "Same" means that the page
differs only by the hidden comments and by white space a reader cannot see. "Break" means one more paragraph break.

### Decision table

The place in **bold** is the one to write. "Own line" is a line that holds only the marker, with the
container's prefix or indentation, just before the word's line. For a list item, that line is the item's bullet line.

| First word of | Own line | End of the previous line | Inline before the word |
| --- | --- | --- | --- |
| A paragraph after a blank line, right under a heading, or first in the document | **Same** | Same, but in the previous block (nothing before the first block) | Broken |
| A setext heading (`Title`, then `===`) | **Same** | Same, but in the previous block | Broken |
| A quote's first paragraph, or its later paragraphs | **Same** | Same, but in the previous block | Broken |
| A list item: first, later, loose, nested | **Same** (Sphinx: looser list, question 2) | Same, but in the previous block | Broken |
| A later paragraph of a list item | **Same** | Same, but in the previous paragraph | Broken |
| An admonition's body after a blank line, or its later paragraphs | **Same** | Same | Broken |
| An untitled admonition's body, right under the opening line | Break | **Same**: `:::{note} [S]` | Broken |
| The same, with option lines | Break | **Same**, on the opening line, before the options | Broken |
| The same, nested 2 or 3 deep | Break | **Same**, on the innermost opening line | Broken |
| A titled admonition's body, right under the title | Break | **Same**, end of the title line (today's place) | Broken |
| An untitled card, a `grid-item`, or a second card | Break | **Same**, on its own opening line | Broken |
| A titled card's body, right under the title | Break | **Same**, end of the title line | Broken |
| A GitHub alert's body, right under `> [!NOTE]` | Break (GitHub still shows the alert) | **Same**: `> [!NOTE][S]`, no space | Broken |
| A GitHub alert's body after an empty `>` line † | **Same** | Not measured | Broken |
| A line that continues a paragraph | Break | **Same**, and in the same block (today's place) | Broken |
| A task item, after `- [ ] ` | Moves the text off the box's line | Not used | **Same** |
| A `##` heading, a title of an admonition or a card | Not used | Not used | **Same** |
| The first word of a table cell † or of a footnote † | Not used | Not used | **Same** (today's place) |
| A paragraph after a closed admonition and a blank line † | **Same** | Not used | Broken |
| A paragraph right after an inner closing fence, no blank line | Break | Breaks the fence in Sphinx and Studio | Broken: question 1 |
| The body of a directive written with backticks | Shown as code | Shown as code | Shown as code: question 3 |

### The plain page, present and new, for the places chosen

| Case | Present page | Page with the chosen place |
| --- | --- | --- |
| Paragraph, own line | `<p>Intro.</p> <p>Inner <strong>b</strong>.</p>` | Identical, with the comment between the two paragraphs |
| List item, own line | `<li>Inner <strong>b</strong>.</li>` | `<li>`, comment, line end, `Inner <strong>b</strong>.</li>`: shown the same |
| `:::{note} [S]` | `<p>:::{note}⏎Inner <strong>b</strong>.⏎:::</p>` | Identical, plus one invisible space before the first line end |
| `> [!NOTE][S]` | `<blockquote><p>[!NOTE]⏎Inner <strong>b</strong>.</p></blockquote>` | Identical (and on GitHub, the same alert) |
| Card, end of its opening or title line | `<p>…:::{grid-item-card} Title⏎Inner <strong>b</strong>.⏎:::…</p>` | Identical apart from white space |

The own line under an opening line, for comparison, gives `<p>:::{note}</p> <p>Inner <strong>b</strong>.⏎:::</p>`: the
paragraph break the owner refused. It is never written.

**The space matters.** After a directive's opening line there is a space before the marker: without it Sphinx no longer
sees the directive. After `[!NOTE]` there is none: with a space GitHub loses the alert.

## What changes

### 1. Placement of a first word (`src/core/comments/inFilePlacement.ts`)

- `inlinePlaces()` follows the decision table. The header comment that states the old rule is rewritten.
- Written source: `Intro.`, blank line, `<!-- COMMENT:t_x:start -->`, `Inner<!-- COMMENT:t_x:end --> text.` for a
  paragraph; `:::{tip} <!-- COMMENT:t_x:start -->`, then `Inner<!-- COMMENT:t_x:end --> text.` for an admonition.
- The present places stay behind the new one, in their present order, for when it fails a page check.
- CR-652's rule applies: no marker is written on a line that holds a thread block, and no other thread is changed.
- Deleting the thread gives back the document as it was, byte for byte: no empty line or trailing space is left.

### 2. Placement in a title

- A word of an admonition title or a card title takes both markers inline, right around the word:
  `:::{tip} <!-- COMMENT:t_x:start -->Inner<!-- COMMENT:t_x:end --> title`.

### 3. Studio's renderer

The marker is hidden and the thread highlights exactly the word in each new place. Without markers, every page renders as
today. Four things are missing now:

- **Untitled admonition**, marker alone on the opening line: the generated title ("Note") disappears today. It stays,
  and it is not part of the highlight.
- **Card title** (`src/core/render/mystGridToctree.ts`): markers show as text today. They are hidden, and a marker alone does
  not create a title.
- **`grid-item`**: the page is right, but the start marker is lost, so there is nothing to highlight from.
- **GitHub alert** (`src/core/render/mystGithubAlerts.ts`): `> [!NOTE][S]` shows a plain quote today. It stays an alert. The alert
  pattern in `src/core/mapping/rawCopyScan.ts` accepts the marker too.

`src/core/render/commentMarkers.ts` (`convertThreadMarkers`) is where markers become hidden elements.

### 4. Page checks

Not relaxed. The plain reader's page and the Studio page must both be the same before and after, as today.

### 5. Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-046`: S1 gets the decision table's places, titles and the highlight. S4 is kept for other
  readers' pages. S7 (markers render hidden) covers the new places.
- `SwRS-MDOKFSTUDIO-REVIEW-049` (thread moved from a comments file) and `-083` (moved edge of a thread) use the same
  planner: correct any sentence the new rule makes false.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 6. CFM specification: version 0.2

The rule in CONTRIBUTING.md ("The CFM specification") is: a changed rule of a published version makes a new version. CFM 0.1
is published: it is in tag `v1.18.0`, in the changelog and in the 1.18.0 release notes. So:

- `docs/cfm/0.2/` is added (`index.md`, `files/`, `_schema/`) with the new text for "Where the markers go", examples of the
  new places, and `test/core/render/cfm-spec-examples/0.2.json`. `docs/cfm/0.1/` stays as it is.
- 0.2 states that a line never starts with the start marker followed by text, and why.
- `test/site/cfmSource.ts` names "Where CFM 0.1 differs from GFM" as a fixed heading: it accepts each version.
- The published page at `cfm/` shows 0.2, as the owner expects.

### 7. Other texts that state the old rule

`docs/user/review-comments.md` (from "The markers go exactly around the selected text"),
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` (it also forbids a marker after `:::{note}` and `> [!NOTE]`) and its
`references/examples.md`.

## What does not change

- The thread block stays below the top-level block.
- Threads already in a document are not rewritten or moved, and the old places are still read.
- The end marker's place, and the place of any word that does not open a line, outside titles.
- No setting, command, message or card is added.

## Out of scope

- Repairing threads saved with the old placement.
- The other known limits listed in `SwRS-MDOKFSTUDIO-REVIEW-046` S2.
- Tabs and dropdowns as a goal of their own. The first body word of a tab has the same fault (the tab title is
  highlighted too). If the shared rule fixes it, a test records it.

## Evidence

1. **Reproduction first.** Core tests in `test/core/comments/inFilePlacement.test.ts` for each row of the two reproduction
   tables, LF and CRLF, shown failing before the fix. Each checks the written text, the block that holds the start marker, and
   both unchanged pages.
2. **Other readers.** Every row of the decision table is a test on the plain reader's page, LF and CRLF. The chosen places
   are also run once through GitHub's renderer and Sphinx, with the result in the report. This includes what was not
   measured: grids in Sphinx, the † rows, and an alert with a title of its own (`> [!NOTE] Title`).
3. **Highlight in Chromium.** In `test/page/commentInContainerInChromium.test.ts`, the marks are exactly the selected word for a
   plain paragraph, a list item, a task item, a nested admonition, a second card, a `grid-item`, a titled card's body, an
   alert, and both kinds of title.
4. **Rendering.** Tests in `test/core/render/commentMarkers.test.ts` for the four renderer changes, with the generated title and
   the alert kept.
5. **Real Studio window, before and after.** Select the first word on the page and comment, for: a paragraph after a paragraph, an
   admonition in an admonition, an admonition in a card, the second card, an alert, an admonition title and a card title.
   Report the saved source and the highlighted text. No image shows the username or the home folder.
6. **Deletion.** For each new place, deleting the thread restores the original document.
7. **Existing tests.** An assertion changes only when it states the old place (such as `Intro.[S]` before a paragraph, a note or
   an alert). The report lists each one with its reason. Expected highlights do not change.
8. **Gates.** `just check` and `just preflight` pass. The real VS Code jobs pass on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Questions for the Chief of Staff

1. **A paragraph right after an inner closing fence, with no blank line: which limit do we keep?** No place inside the
   paragraph keeps the other readers' pages. For `:::{tip}`, `One.`, `:::`, `Inner **b**.` inside a `::::{note}`:
   - Present plain page: `<p>::::{note}⏎:::{tip}⏎One.⏎:::⏎Inner <strong>b</strong>.⏎::::</p>`
   - With an own line: `<p>::::{note}⏎:::{tip}⏎One.⏎:::</p> <p>Inner <strong>b</strong>.⏎::::</p>`
   - With `:::[S]`: the plain page is the same, but Sphinx and Studio no longer see the closing fence.

   *Recommendation: keep today's place and record it as a known limit in requirement 046 S2, wrong highlight included.* A blank
   line in the source avoids it.
2. **Is a looser list in Sphinx acceptable?** With the marker on the bullet line, GitHub and CommonMark show the list as before.
   Sphinx keeps the text and the items but drops the list's `simple` class, which some themes use for tight spacing.
   Before: `<ul class="simple"><li><p>Inner…`. After: `<ul><li><p>Inner…`. The only place without this effect is
   today's, in the previous block. *Recommendation: accept it.*
3. **A directive written with backticks: is the own line right?** A plain reader shows its body as code, so any marker in
   it is visible there, the end marker included. This is already a known limit of requirement 046 S4.
   - Present plain page: `<pre><code>Inner text.</code></pre>`
   - With an own line: `<pre><code><!-- COMMENT:t_x:start -->⏎Inner<!-- COMMENT:t_x:end --> text.</code></pre>`

   *Recommendation: yes. Studio and Sphinx pages stay the same and the thread is in its block.*
4. **CR-652 and CFM.** CR-652's specification recommends a clarifying sentence in CFM 0.1 with no new version, and this change
   adds 0.2. *Recommendation: CR-652 keeps its choice, and 0.2 starts from the 0.1 text as CR-652 leaves it.*
