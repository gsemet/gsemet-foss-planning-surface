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
| A paragraph directly followed by `$$` math | whole block | exact, except, for a selection on the page, in the first paragraph of a definition in a definition list, or in a tab item (display math in a tab item widens to the tab set, as before) |
| A heading indented four spaces after a list item | whole block | exact |
| A block ending in a literal backslash | whole block | exact, unless the selection ends on the backslash |
| An `<img>` tag on its own line that closes a note, tab, card, dropdown or alert | exact, except: the other tab highlighted in a tab item, about 15px of space under the image right under an HTML comment, and a moved comment in an alert after a fenced code block taking the alert from its first line | exact, no extra space, except the known limits: whole container, a badge, or (a moved comment after raw HTML and a blank line) a badge and about 15px of space |
| A reference link written `[URL]` that has a definition, inside a sentence | whole paragraph | exact |

The remaining limits are listed under "Known limits" in
[the review comments page](https://github.com/gsemet/markdown-okf-schema-studio/blob/8f7f7f133026f2401a60058add66fb4c09a641b6/docs/user/review-comments.md).

## Known gaps

- A passage that starts on an `<img>` tag closing a note, dropdown, card or tab item can still take the directive from its start, for example after a table, a `***` rule or `$$` math. The previous release does the same; the known limits give the full list.
- An `<img>` tag right under a footnote definition still widens or loses the highlight in several forms, such as a one-token or heading definition. The previous release does the same; the known limits list them.
- "Copy as Markdown" still copies more than the selection in two cases, as the previous release does: words under a heading that opens a tight list item, outside a note or an alert, copy the heading with its list marker, and a selection in the first paragraph of a definition that `$$` math follows with no blank line copies the whole definition list. The settings page lists both.
- Some sentences of the known limits and of SwRS-MDOKFSTUDIO-REVIEW-226 say a highlight widens less than it can. For a passage selected on the page, words under a heading that opens a tight list item, or in a tab item with `$$` math inside a note, can take the whole top-level block (the whole list or the whole note), not only the item or the tab. The writing skill says the same of the tab case. This is left on purpose for a follow-up documentation change.
- The settings page and SwRS-MDOKFSTUDIO-BLOCK-273 may also state imprecisely how much a copy takes in a definition list that `$$` math follows. This is left to the same follow-up.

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
| Second item of a tight list | ![before](https://github.com/user-attachments/assets/7b9aec5f-5f93-4ae3-89e2-494a21fb50f9) | ![after](https://github.com/user-attachments/assets/2f3ecb21-5472-4c97-ac42-dec657ca6fc6) |
| Cell of a quoted table | ![before](https://github.com/user-attachments/assets/2a5dd154-e2e1-4d66-a09c-5a82f16e3e97) | ![after](https://github.com/user-attachments/assets/d85ac45f-d07b-4aff-ac64-c64881cd4b16) |
| Word of a footnote definition | ![before](https://github.com/user-attachments/assets/444edb9a-1d5a-432f-9873-43381cc8a889) | ![after](https://github.com/user-attachments/assets/0fe9dd2f-3e66-48df-b909-9bf55b9278b5) |
| Paragraph before `$$` math | ![before](https://github.com/user-attachments/assets/0dd093c2-399f-46cb-9dd4-c3f2f3c54a03) | ![after](https://github.com/user-attachments/assets/01fec417-e395-458a-bbfc-dc31ddf565a3) |
| Indented heading | ![before](https://github.com/user-attachments/assets/85d4a493-efa3-48d5-82a4-403a66a6f08e) | ![after](https://github.com/user-attachments/assets/fa15d34f-d11c-4661-80e3-5b3827f919da) |
| Image closing a note, under an HTML comment (no more extra space) | ![before](https://github.com/user-attachments/assets/a2b776d8-d36d-48a1-8917-a6b08e9ee286) | ![after](https://github.com/user-attachments/assets/9830d272-e861-43b5-9b07-8a4f1aec792f) |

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
- [x] Local gates: `just preflight`, which runs `just check`, passed at `8f7f7f1` (on Windows: static and security stages)
- [x] Review: the code was reviewed at `fa2f8c4`, before the rebase, and the conflict resolution at `8f7f7f1`; the documentation sentences listed in Known gaps were found imprecise and left as they are
- [x] CI green at `8f7f7f1`

## Internal references

- CR-586 comment-highlight-exact-remaining-cases

🤖 Generated with [Claude Code](https://claude.com/claude-code)

