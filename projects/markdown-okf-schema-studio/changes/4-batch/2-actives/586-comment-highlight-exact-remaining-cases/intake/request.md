# Comment highlight: exact placement in the remaining cases

Make the comment highlight exact in the cases where it still widens beyond the selected text.

Owner decisions (grill of 2026-12-10):
- highlight-Q1: one change and one pull request for the older widenings and the own-line img case.
- highlight-Q2: fix what stays simple and costs no performance; document the rest as known limits.

Re-check each case against main first. Also correct the wrong wording about the own-line img forms in docs/user/review-comments.md, the writing skill references and SwRS-MDOKFSTUDIO-REVIEW-226.

## Own-line img closing a directive

### Own-line img closing a directive adds preview space when commented

Own-line img closing a directive or alert adds preview space when commented

Left by pull request 607 (2026-12-04), accepted by the owner to merge as is. A comment ending on an own-line <img> that closes a directive or a GitHub alert can add 14px of preview space when an HTML comment or $$ block is directly above, a two-line definition is above or after, or an {index} is after (main does not). The user docs, the writing skill and SwRS-MDOKFSTUDIO-REVIEW-226 wrongly say these forms widen: correct the wording with the fix. Take with CR-545's 04-leftovers.md.

## Leftovers of CR-545 (04-leftovers.md)

### Left to fix after pull request 607

Written 2026-12-04 when the owner cut the work short; completed by the Driver (lease 2). Re-check
each against what is merged. All placements below widen to the whole top-level block (none is
refused), and behave as on `main` (`f2fb635`).

### Returned to `main`'s behaviour by the cut

- A later paragraph or heading of a footnote or definition list indented four spaces or more:
  `    Second plain words here`, `    See ![alt](a.png) now`, `    See https://example.com/x now`,
  `    ## Head title` after `[^1]: First.` or `: First.` and a blank line. Rulings 1 and 2 of the
  specification (inline markers for plain words there) are withdrawn by the amendment.
- Words of a footnote definition: `[^1]: The first note.`
- A list item written over two lines in a tight list, at top level or in a quote.
- A table without outer pipes (`Alpha | Beta`), or a table in a quote or an alert
  (`> | alpha | bravo |`).
- A paragraph that display math follows with no blank line (`plain words`, then `$$`).
- An indented heading after a list item (`    ## Head title` under `1. item`).
- Any words of a `{list-table}` with a row that ends in a literal backslash (`  - y\`).
- `alpha words` under `  (tgt)=` in a list item (after `- one` and a blank line).
- "Copy as Markdown": a literal backslash that ends its text and a heading indented four spaces or
  more are copied as on `main`.

- A selection that ends on an `<img>` tag that is a block of its own and is the last content of a
  directive or a GitHub alert (`:::{note}`, `words first`, a blank line,
  `<img src="a.png" alt="alt">`, `:::`): round 8, verifier claim S1.
- A table in a later indented part of a footnote or definition list
  (`    | cell words | y |` after `[^1]: First.` and a blank line).
- A paragraph, heading or list item whose last line ends in a literal backslash
  (`some plain words here\`, then `<div>raw</div>`).

### Still worse than `main`, accepted by the owner (2026-12-04, order O-127)

- A comment ending on an `<img>` block that is last in any directive or GitHub alert can add 14px
  of preview space under it where an HTML comment (`<!-- c -->`) or a `$$` block is directly above
  the image, or a definition over two lines is directly above or after it (`[l]:` then `b.md`;
  `[l]: b.md` then `"title"`; `[^1]: first` then `    second`), or an `{index}` directive is
  directly after it (Verifier at `76bebdc`, `work/verify.md`). There may be other neighbours, not covered by the acceptance
  (`src/core/comments/inFilePlacement.ts`, rule `endsContainerImage`, about line 297).
  `docs/user/review-comments.md` (about line 122), the writing skill (`references/examples.md`,
  about line 253) and the REVIEW-226 row say such a passage widens: not so in these forms.
- The image-only note and alert forms have no test row of their own.

### Limits kept from before the cut (also on `main`)

- A footnote definition of one token (`[^1]: ![alt](a.png)`, `[^1]: Word.`), or one token followed
  only by a title (`[^1]: See (accessed today)`).
- Words, or the image, of a tag line that opens a block of raw HTML with words under it
  (`<img src="a.png">`, then `caption words`).
- An end inside a block of raw HTML outside any quote, list or note (`<div>hello world</div>`).
- Words of a `{list-table}` inside a note, a dropdown, a version note, a quote or an alert, except
  in a tab item that such a block holds.
- A thread inside an HTML `<table>` shows no highlight.
- `ab_https://e.org/x` also highlights the underscores before the address.
- After `- one\`, a passage starting on `- two words` also highlights the backslash.
- In a backtick-fenced directive (```` ```{note} ````, ```` ```{list-table} ````) a plain Markdown
  reader shows the markers. There, as on `main`, an end widens to the whole block when it is inside
  an image or a URL, beside an image that is a paragraph of its own, or in a paragraph, list item or
  cell that holds an `<img>` tag (`See <img src="a.png"> now words`), `![label]`, an image with
  brackets in its description or parentheses in its address (`![a [b] c](x.png)`,
  `![a](x_(1).png)`), an image written over two lines or an image after a link
  (`[docs](b.md) ![x](y.png)`). An `<img>` alone in a cell of a backtick-fenced `{list-table}`
  still widens to the table.

### Also seen, not fixed

- "Copy as Markdown" of words under a heading that opens a list item (`- ## Title`, then words), or
  of a paragraph that display math follows, takes more than the words.
- "Copy as Markdown" (default settings) of a selection that starts inside link text and ends on an
  image cuts the link, exactly at the selection (`[docs](b.md)` then `![x](a.png)`).
- A URL written in the text of a link (`[https://e.org/path/page docs](b.md)`) is words, not a
  whole construct. A shortcut reference text (`[URL]`) was not probed.

Follow-up items: `1-inbox/own-line-img-closing-a-directive-adds-pr` (the 14px forms and the wrong
wording, accepted as an exception for pull request 607);
`1-inbox/comment-highlight-older-widenings-left-a` (the older widenings).
