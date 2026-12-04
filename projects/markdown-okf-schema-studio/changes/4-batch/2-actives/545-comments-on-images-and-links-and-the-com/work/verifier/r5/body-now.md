## Summary

Review comment threads are stored in the Markdown file, between two hidden markers. A selection that
started or ended on an image or a URL could still take the whole paragraph's block, table or list,
and so could one on an `<img>` tag alone on its line. The comment now stays around what was selected,
and the highlight covers it.

This pull request also adds the feature clip of comment threads, `comment-thread-in-file` (see
Clip). Its agent is scripted: no real AI agent runs in the take.

Follow-up of #606. Refs #604.

## Deliverables

A passage that holds words and an image or a URL has its markers just outside the whole construct,
never inside, and the highlight covers it (an image, which has no text, gets a frame):

```markdown
| Weekly | <!-- COMMENT:t_1a2b3c4d:start -->see ![load graph](load.png)<!-- COMMENT:t_1a2b3c4d:end --> |

Read <!-- COMMENT:t_9c0d1e2f:start -->the notes at https://example.com/notes<!-- COMMENT:t_9c0d1e2f:end --> first.
```

| Selection on | Before | After |
| --- | --- | --- |
| an image `![alt](a.png)`, or its alternative text | whole block, table or list | the image, framed |
| `<https://example.com>`, an email autolink, a bare or `www.` URL | whole block, table or list | the whole URL |
| an inline `<img>` tag | whole block | the image, framed |
| an `<img>` tag that is an HTML block of its own (`> <img src="a.png" alt="alt">`), not last in a directive or alert | whole quote, note or list | the image, framed |
| an `<img>` tag alone in a cell of a `:::{list-table}` | whole table | the image, framed |
| `https://e.org/x` in `ab_https://e.org/x`, which the preview does not link | also the text before it | `_https://e.org/x` |

These rows do not all hold in a backtick-fenced directive: see Known gaps. A URL written in the text
of a link is words, not a whole construct.

## Clip

![Clip: a comment on a passage, the agent's reply and proposal, then the accepted change](https://github.com/gsemet/markdown-okf-schema-studio/raw/76bebdc4c5b70b842bd6a97f63ef2527152fa0b6/docs/demo-video/clips/comment-thread-in-file/comment-thread-in-file.gif)

17.5 s, 1280x720:
[MP4](https://github.com/gsemet/markdown-okf-schema-studio/raw/76bebdc4c5b70b842bd6a97f63ef2527152fa0b6/docs/demo-video/clips/comment-thread-in-file/comment-thread-in-file.mp4),
[WebM](https://github.com/gsemet/markdown-okf-schema-studio/raw/76bebdc4c5b70b842bd6a97f63ef2527152fa0b6/docs/demo-video/clips/comment-thread-in-file/comment-thread-in-file.webm).

The agent in the clip is scripted: the scenario writes the Markdown file on disk, the way an
external agent would. Real VS Code window, Windows, a VSIX of this branch.

## Changes

- `src/core/comments/inFilePlacement.ts`, `inFileSource.ts`, `inFileThreads.ts`: where the markers
  go for these constructs.
- `src/core/mapping/rawCopyAlignment.ts`, `rawCopyInline.ts`: the selection is found in the source
  for images (brackets in their text, parentheses in their address), reference images, `<img>` tags
  and images that wrap over lines ("Copy as Markdown" uses the same alignment).
- `src/core/render/`: markers around raw `<img>` tags leave the rendered page unchanged (except as in
  Known gaps, "Worse than `main`"), and an
  `<img>` in a list inside an alert keeps its source line.
- `src/page/modules/`: an image under a highlight is framed and opens its thread; Auto width does not
  measure a table again for it. `src/core/export/exportContent.ts`: the HTML export drops the button
  role of a framed image.
- `.secrets.baseline`: two audited false positives of the new tests, one stale allowance removed.
- User documentation, writing skill, requirement `SwRS-MDOKFSTUDIO-REVIEW-226`, CHANGELOG.
- `docs/demo-video/clips/comment-thread-in-file/`: the feature clip and its storyboard.

## Impacts

- A comment on an image or a URL highlights it alone instead of its whole block.
- `![citation needed]` with no such reference is text and takes markers around the selected words.
- "Copy as Markdown" copies the whole source of an image with brackets in its text or parentheses
  in its address, and of an `<img>` tag.
- "Copy as Markdown" of a selection that starts or ends on an image inside a link copies the
  selected part only, as it does for words, so it can hold half a link.

A drag from `see ` into the address in a table cell, before (`main`) and after:

![Before: the whole table is highlighted](https://github.com/user-attachments/assets/17202741-cee3-485b-bc8a-3242a49732e3)

![After: the words, the framed image and the address are highlighted](https://github.com/user-attachments/assets/c361c8f4-00e6-4de2-8c95-39b7ba49966f)

## Blast radius

Grade: **2**. It changes where comment markers are written in the user's Markdown file, and code
shared with "Copy as Markdown", the HTML export and Auto width. A revert restores the previous
placement; markers already written stay valid.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates
- [x] Review
- [x] Verified at `76bebdc`
- [x] CI green

## Autonomous decisions

- A thread marker between two raw HTML tags stays in their paragraph, so two `<img>` tags in a row
  can be commented.
- To comment on an image, the selection must hold some text with it: an image selected alone shows no
  Comment button, as before.
- A web address that touches the text before it (`ab_https://e.org/x`) takes its underscores, or the
  whole word where there is none: a marker right beside it would turn it into a link.
- The change was cut short on the maintainer's word: a further reading of the source that was worse
  than `main` in some places was withdrawn, and those places behave as on `main` (see Known gaps).

## Known gaps

The comment takes the whole top-level block (the whole quote, list or note around it), as on `main`:

- An end in a later paragraph or heading of a footnote or definition list indented four spaces or
  more: `    Second plain words here`, `    See ![alt](a.png) now` or `    ## Head title` after
  `[^1]: First.` or `: First.` and a blank line. In a footnote, a comment inside it shows a badge; a
  definition list is highlighted whole.
- Words of a footnote definition: `[^1]: The first note.`
- A list item written over two lines in a tight list, at top level or in a quote.
- A table written without outer pipes (`Alpha | Beta`), or inside a quote or an alert
  (`> | alpha | bravo |`).
- A paragraph that display math follows with no blank line (`plain words`, then `$$`), at top level,
  in a quote, a note, a dropdown, a footnote or a definition list, in a loose list or in a list
  item's second paragraph. The first paragraph of an
  item of a tight list, at top level, nested or in a quote, takes exact markers (`- words` then
  `  $$`, `> - words` then `>   $$`).
- An indented heading after a list item (`    ## Head title` under `1. item`).
- A selection that ends on an `<img>` tag that is a block of its own and is the last content of a
  directive (a note, a warning, a dropdown, a tab item, a card) or of a GitHub alert
  (`:::{note}`, `words first`, a blank line, `<img src="a.png" alt="alt">`, `:::`). Some forms do
  not widen: see "Worse than `main`" below.
- A table in a later indented part of a footnote or definition list
  (`    | cell words | y |` after `[^1]: First.` and a blank line).
- A paragraph, heading or list item whose last line ends in a literal backslash
  (`some plain words here\`, then `<div>raw</div>`).
- A footnote definition of one token with no space (`[^1]: ![alt](a.png)`,
  `[^1]: https://example.com/x`, `[^1]: Word.`), or one such token followed only by a title
  (`[^1]: See (accessed today)`).
- Words under a tag line that opens a block of raw HTML (`<img src="a.png">`, then `caption words`
  on the next line), or the image of that line.
- An end inside a block of raw HTML outside any quote, list or note (`<div>hello world</div>`):
  there can be no highlight, and the thread shows a badge.
- An end on a literal backslash the preview shows at the end of a line, and any words of a
  `{list-table}` with a row that ends in one (`  - y\`).
- Any words of a `{list-table}` written inside a note or another admonition, a `{dropdown}`, a
  version note (`{versionadded}`, `{versionchanged}`, `{deprecated}`), a quote or an alert, except
  one that a tab item holds inside an admonition or a dropdown.

Other limits:

- **Worse than `main`**, not fixed: a comment ending on an `<img>` tag that is a block of its own,
  last in any directive (note, warning, dropdown, tab item, card and the others) or in a GitHub
  alert, can add 14px of space under the image in the preview where something that draws no
  paragraph sits beside the image. Seen with: an HTML comment (`<!-- c -->`) or a `$$` block
  directly above it; a definition written over two lines directly above it or after it (a link
  definition, `[l]:` then `b.md`, or `[l]: b.md` then `"title"`; a footnote definition,
  `[^1]: first` then `    second`); an `{index}` directive directly after it. There may be other such
  neighbours. The maintainer accepted the forms named here as an exception to "no regression
  against `main`", to merge as is. The user documentation, the writing skill and the requirement
  `SwRS-MDOKFSTUDIO-REVIEW-226` say such a passage takes the whole block; in these forms it does
  not, and that wording is left for a follow-up change.
- In a backtick-fenced directive (```` ```{note} ````, ```` ```{list-table} ````), a plain Markdown
  reader shows the markers as text, and an end inside an image or a URL, or beside an image that is a
  paragraph of its own, widens to the whole block. So does an end in a paragraph, list item or cell
  there that holds an `<img>` tag (`See <img src="a.png"> now words`), `![label]`, an image with
  brackets in its description or parentheses in its address (`![a [b] c](x.png)`,
  `![a](x_(1).png)`), an image written over two lines or an image after a link
  (`[docs](b.md) ![x](y.png)`), as on `main`.
- Words under a target line inside a list item, a quote or a note (`- one`, a blank line,
  `  (tgt)=`, `  alpha words`): the highlight also takes the text before the target.
- After a list item that ends in a literal backslash (`- one\` then `- two words`), a passage
  starting on the next item also highlights that backslash.
- A web address that touches the text before it (`ab_https://e.org/x`) also highlights the
  underscores before it, or the whole word where there is none (`abhttps://e.org/x`).
- A thread inside an HTML `<table>` is kept but shows no highlight.
- The block editor and the table cell editor show the raw markers
  (`<!-- COMMENT:t_1a2b3c4d:start -->week 3<!-- COMMENT:t_1a2b3c4d:end -->`).

## Performance

Measured at `a37d67c`, headless Chromium, 6 repetitions, against a one-word edit on `8a9df92`. Times
leave out the file write (146 to 156 ms; with it a save takes 314 to 401 ms).

| Setup | Edit mode | Comment save: elements, ms | Word edit: elements, ms | Time ratio |
| --- | --- | --- | --- | --- |
| Margin width, git | off | 75, 161 | 3076, 179 | 0.90 |
| Margin width, git | on | 3194, 190 | 4981, 193 | 0.98 |
| Auto width, no git | off | 74, 195 | 8654, 212 | 0.92 |
| Auto width, no git | on | 3193, 241 | 10559, 257 | 0.94 |
| Auto width, git | off | 77, 199 | 8657, 206 | 0.96 |
| Auto width, git | on | 3196, 247 | 10562, 259 | 0.95 |

The save restyles the same elements as before this change, in time ratios of 0.98 to 1.03. The
commits after `a37d67c` change no page, style or renderer file.

<details>
<summary>Details</summary>

## Internal references

CR-545 comment-images; follow-up of CR-543 comments-in-file.

</details>

