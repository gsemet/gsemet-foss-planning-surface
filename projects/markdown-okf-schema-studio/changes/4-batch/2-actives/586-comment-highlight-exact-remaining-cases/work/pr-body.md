## Summary

A review comment in the preview marks the passage you selected. In several shapes of Markdown it
marked the whole block instead, or added space under a commented image. This change makes the
highlight exact in the shapes that could be fixed simply, and documents the ones that remain.

## Deliverables

The highlight now covers only the selected passage in these cases:

| Where the selection is | Before | After |
| --- | --- | --- |
| Words of a footnote definition, also in a quote, an alert, a note or a list item (not a selection from its first character) | a badge at top level, the words that refer to the footnote in a container | exact |
| A list item written over two lines in a tight list, also in a quote, also with a code span or `$…$` math broken across the lines or a leading `<kbd>` | whole list at top level or in a quote (already exact in a note or an alert) | exact, except (for a selection on the page) words under a heading inside the item, or where a link's `(…)` part or an HTML tag is broken across the lines, the item holds `$$` math inside a line, under a block of raw HTML, or a later line starts like a numbered item (`2019. was good`) |
| A paragraph that breaks `$…$` math or a `{code}` role over two lines | whole paragraph | exact |
| A table without outer pipes, or inside a quote or an alert | whole block | exact |
| A paragraph directly followed by `$$` math | whole block | exact, except, for a selection on the page, in the first paragraph of a definition in a definition list |
| A heading indented four spaces after a list item | whole block | exact |
| A block ending in a literal backslash | whole block | exact, unless the selection ends on the backslash |
| An `<img>` tag on its own line that closes a note, tab, card, dropdown or alert | exact, except: the other tab highlighted in a tab item, about 15px of space under the image right under an HTML comment, and a moved comment in an alert after a fenced code block taking the alert from its first line | exact, no extra space, except the known limits: whole container, a badge, or (a moved comment after raw HTML and a blank line) a badge and about 15px of space |
| A reference link written `[URL]` that has a definition, inside a sentence | whole paragraph | exact |

The remaining limits are listed under "Known limits" in
[the review comments page](https://github.com/gsemet/markdown-okf-schema-studio/blob/41ddfae0dc986cf48c5d1f23e6fc240e43bab63c/docs/user/review-comments.md).

## Known gaps

- A passage that starts on an `<img>` tag closing a note, dropdown, card or tab item can still take the directive from its start, for example after a table, a `***` rule or `$$` math. The previous release does the same; the known limits give the full list.
- An `<img>` tag right under a footnote definition still widens or loses the highlight in several forms, such as a one-token or heading definition. The previous release does the same; the known limits list them.
- "Copy as Markdown" still copies more than the selection in two cases, as the previous release does: words under a heading that opens a tight list item copy the heading with its list marker, and a selection in the first paragraph of a definition that `$$` math follows with no blank line copies the whole definition list. The settings page lists both.

## Autonomous decisions

- Where an exact marker would add space under an image or drop the marker, the comment takes the whole block, as before; after a block of raw HTML and a blank line, a moved comment on the tag alone shows a badge and the image keeps about 15px of space (a known limit).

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
