## Summary

A review comment in the preview marks the passage you selected. In several shapes of Markdown it
marked the whole block instead, or added space under a commented image. This change makes the
highlight exact in the shapes that could be fixed simply, and documents the ones that remain.

## Deliverables

The highlight now covers only the selected passage in these cases:

| Where the selection is | Before | After |
| --- | --- | --- |
| Words of a footnote definition, also in a quote or an alert (not a selection from its first character) | whole block | exact |
| A list item written over two lines in a tight list, also in a quote, also with a code span or `$…$` math broken across the lines or a leading `<kbd>` | whole block | exact, except words under a heading inside the item, or where a link's `(…)` part or an HTML tag is broken across the lines, the item holds `$$` math inside a line, under a block of raw HTML, or a later line starts like a numbered item (`2019. was good`) |
| A table without outer pipes, or inside a quote or an alert | whole block | exact |
| A paragraph directly followed by `$$` math | whole block | exact, except in a definition list's first paragraph |
| A heading indented four spaces after a list item | whole block | exact |
| A block ending in a literal backslash | whole block | exact, unless the selection ends on the backslash |
| An `<img>` tag on its own line that closes a note, tab, card, dropdown or alert | whole block, or 14px of extra space under the image | exact, no extra space; whole block or a badge in some forms, such as the tag right under `[^1]: first` or a raw HTML block |
| A reference link written `[URL]` that has a definition | whole paragraph | exact |

The remaining limits are listed under "Known limits" in
[the review comments page](https://github.com/gsemet/markdown-okf-schema-studio/blob/41ddfae0dc986cf48c5d1f23e6fc240e43bab63c/docs/user/review-comments.md).

## Known gaps

- A passage that is only an `<img>` tag closing a note, dropdown or card still takes the whole block after a table, a `***` rule, a `%` comment, a `(target)=` line or a `$$` block and a blank line. The previous release does the same, and the documented limits do not list it.
- Two footnote definition forms followed by an `<img>` tag still widen or lose the highlight. They are a definition holding a heading and one ending in an indented code fence or a rule; the previous release does the same.

- "Copy as Markdown" of words under a heading that opens a tight list item (`- ## Title`, then words) copies the heading line instead of the words; the previous release does the same.

## Autonomous decisions

- Where an exact marker would add space under an image or drop the marker, the comment takes the whole block, as before.

## Changes

- The renderer keeps a comment's end marker inside the paragraph of an own-line `<img>` tag, so the
  container's spacing rules still apply to the image. The earlier rule that widened such a comment
  to the whole block is removed; it widens only where the renderer cannot keep the marker with the
  image.
- The placement of a comment in the source now reads tight list items over several lines, quoted and
  bare tables, `$$` math after a paragraph, indented headings, a final backslash and footnote text.
- "Copy as Markdown" shares that source alignment, so what it copies follows the same fixes.
- User documentation, the writing skill and the requirement on comment placement say the same.

## Impacts

| Selection | Before | After |
| --- | --- | --- |
| Second item of a tight list | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-tight-two-line-item.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-tight-two-line-item.png) |
| Cell of a quoted table | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-quoted-table.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-quoted-table.png) |
| Word of a footnote definition | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-footnote-words.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-footnote-words.png) |
| Paragraph before `$$` math | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-paragraph-before-math.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-paragraph-before-math.png) |
| Indented heading | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-indented-heading.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-indented-heading.png) |
| Image closing a note, under an HTML comment (no more extra space) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/before-img-note-under-html-comment.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/after-img-note-under-html-comment.png) |

Comments created from now on are placed on the selected passage in the cases above. No change to the
format of stored comments.

## Blast radius

The source alignment is shared by comment placement and "Copy as Markdown", so both can move. A
plain `git revert` restores the previous placement; comments already written stay valid.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at `fa2f8c4`; `just preflight` passed at `41ddfae` (on Windows: static and security stages)
- [x] Review at `fa2f8c4`
- [x] CI green at `41ddfae`

## Internal references

- CR-586 comment-highlight-exact-remaining-cases

🤖 Generated with [Claude Code](https://claude.com/claude-code)
