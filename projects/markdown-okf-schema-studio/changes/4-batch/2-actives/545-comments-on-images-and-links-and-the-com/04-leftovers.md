# Left to fix after pull request 607

Written 2026-12-04 when the owner cut the work short; completed by the Driver (lease 2). Re-check
each against what is merged. All placements below widen to the whole top-level block (none is
refused), and behave as on `main` (`f2fb635`).

## Returned to `main`'s behaviour by the cut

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

## Limits kept from before the cut (also on `main`)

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
  reader shows the markers.

## Also seen, not fixed

- "Copy as Markdown" of words under a heading that opens a list item (`- ## Title`, then words), or
  of a paragraph that display math follows, takes more than the words.

Follow-up item: `1-inbox/comment-highlight-older-widenings-left-a`.
