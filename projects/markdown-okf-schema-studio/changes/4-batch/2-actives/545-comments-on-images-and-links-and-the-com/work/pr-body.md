## Summary

Review comment threads are stored in the Markdown file, between two hidden markers. A selection that
started or ended on an image or a URL could still take the whole paragraph's block, table or list,
and so could one on an `<img>` tag alone on its line, or on words of an indented later paragraph of a
footnote or a definition list. The comment now stays around what was selected, and the highlight
covers it.

Follow-up of #606. Refs #604.

## Deliverables

The markers go just outside an image or a URL, never inside, and the highlight covers the whole
construct (an image, which has no text, gets a frame):

```markdown
| Report | <!-- COMMENT:t_1a2b3c4d:start -->![load graph](load.png)<!-- COMMENT:t_1a2b3c4d:end --> |

Read <!-- COMMENT:t_9c0d1e2f:start -->the notes at https://example.com/notes<!-- COMMENT:t_9c0d1e2f:end --> first.
```

| Selection on | Before | After |
| --- | --- | --- |
| an image `![alt](a.png)`, or its alternative text | whole block, table or list | the image, framed |
| `<https://example.com>`, an email autolink, a bare or `www.` URL | whole block, table or list | the whole URL |
| an inline `<img>` tag | whole block | the image, framed |
| an `<img>` tag that is an HTML block of its own (`> <img src="a.png" alt="alt">`) | whole quote, note or list | the image, framed |
| plain words of a later indented paragraph of a footnote or definition list | whole block | those words |

## Changes

- `src/core/comments/inFilePlacement.ts`, `inFileSource.ts`, `inFileLaterParagraphs.ts` (new): where
  the markers go for these constructs.
- `src/core/mapping/rawCopyAlignment.ts`, `rawCopyInline.ts`: the selection is found in the source
  for images, labels, titles and `<img>` tags that wrap over lines, tables in a quote or without
  outer pipes, and footnote definitions ("Copy as Markdown" uses the same alignment).
- `src/core/render/`: markers around raw `<img>` tags leave the rendered page unchanged.
- `src/page/modules/`: an image under a highlight is framed and opens its thread; Auto width does not
  measure a table again for it. `src/core/export/exportContent.ts`: the HTML export drops the button
  role of a framed image.
- User documentation, writing skill, requirement `SwRS-MDOKFSTUDIO-REVIEW-226`, CHANGELOG.

## Impacts

- A comment on an image or a URL highlights it alone instead of its whole block.
- Words of a footnote definition, of a later line of a tight list item and of tables in a quote or
  without outer pipes also take exact markers.
- `![citation needed]` with no such reference is text and takes markers around the selected words.
- Screenshots and a clip of a comment thread: added after verification.

## Blast radius

Grade: **2**. It changes where comment markers are written in the user's Markdown file, and code
shared with "Copy as Markdown", the HTML export and Auto width. A revert restores the previous
placement; markers already written stay valid.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates before commit: `just check`, the Chromium comment and width page tests,
      `just package`
- [ ] Review
- [ ] Verified
- [ ] CI green

## Autonomous decisions

- Plain words of a later indented paragraph of a footnote or definition list take markers around
  exactly the selection, although a plain Markdown reader then shows the marker text in the code
  block it makes of that paragraph (decided by the maintainer's delegate).
- A thread marker between two raw HTML tags stays in their paragraph, so two `<img>` tags in a row
  can be commented.
- To comment on an image, the selection must hold some text with it: an image selected alone shows no
  Comment button, as before.

## Known gaps

The comment takes the whole top-level block (the whole quote, list or note around it):

- A footnote definition of one token with no space: `[^1]: ![alt](a.png)`,
  `[^1]: <https://example.com/x>`, `[^1]: https://example.com/x`,
  `[^1]: <img src="a.png" alt="alt">`, `[^1]: Word.`. A comment on it alone at top level shows a
  badge.
- One such token followed only by a title, which other viewers read as a link definition:
  `[^1]: See (accessed today)`, `[^1]: See "accessed today"`,
  `[^1]: https://e.org/x (accessed today)`.
- A passage that starts or ends on an image, a URL or an `<img>` tag in a later paragraph of a
  footnote or definition list indented four spaces or more: `    See ![alt](a.png) now`,
  `    See https://example.com/x now`, `    <img src="a.png">` after `[^1]: First.` and a blank line.
- A passage that starts at the first character of such a paragraph, such as
  `    Second plain words here`, right after a one-token footnote definition (`[^1]: First.`).
- Words under a tag line that opens a block of raw HTML (`<img src="a.png">`, then `caption words`
  on the next line), or the image of that line.
- An end inside a block of raw HTML outside any quote, list or note (`<div>hello world</div>`,
  `<p align="center">` around `<img>`): there can be no highlight, and the thread shows a badge.

Other limits:

- A plain Markdown reader shows the markers as text in a backtick-fenced directive
  (```` ```{note} ````, ```` ```{list-table} ````) and in a later paragraph of a footnote or
  definition list indented four spaces or more (`    Second plain words here`).
- A passage that starts at the first character of a footnote definition also highlights what the
  preview shows between the text before it and the footnotes.
- After a line that ends in a literal backslash (`- one\` then `- two words`; `  - y\` then
  `* - two` in a `{list-table}`), a passage starting on the next item, row or cell also highlights
  that backslash.
- A thread inside an HTML `<table>` is kept but shows no highlight.
- The block editor and the table cell editor show the raw markers
  (`<!-- COMMENT:t_1a2b3c4d:start -->week 3<!-- COMMENT:t_1a2b3c4d:end -->`).
- A URL inside underscores that the preview does not link (`ab_https://e.org/x`) widens.
- Performance has not been measured on this change yet.

<details>
<summary>Details</summary>

## Internal references

CR-545 comment-images; follow-up of CR-543 comments-in-file.

</details>
