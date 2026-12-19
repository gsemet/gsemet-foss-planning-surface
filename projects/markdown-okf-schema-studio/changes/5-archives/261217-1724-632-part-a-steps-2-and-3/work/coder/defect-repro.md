# The defect this change closes: the page after a comment, then an edit

For the pull request body. Reproduced on the page code before this step, with the test
`test/host-web/commentThenEditInChromium.test.ts` (three cases). The red output is
`evidence/r2-comment-then-edit-red-on-old-page-code.txt`.

## What the reader sees

A comment on a passage or a block does not render the page again: the host sends the page the lines the
comment moved and the markers it added (`previewThreadChange`), and the page renumbers its own content in
place. The page kept, besides its content, a record of what the host had sent for each block (its key and
its line position), and this record was not renumbered. A later edit compared the keys and the positions
the host sent with this stale record, and kept blocks that it should have rebuilt.

Document: 120 sections (`documentOf(sections(120))`), in a Studio in read-write mode.

1. Select "Body paragraph 30", create a comment on it. The host posts `previewThreadChange`; the page
   takes it in place, and the blocks below the comment move down by the lines of the thread block.
2. Set a text from the application: the text without the comment, with "Body paragraph 3" and
   "Body paragraph 110" edited. The blocks between them are at the lines they had before the comment.

Result on the old page code: the block "Body paragraph 60" carries `data-line="481"`, the text has it at
line 475. The comment and the blocks around it still say the lines of the text with the comment. What reads `data-line` of a block (the line it names in the source) is told the wrong line.

A second case, a thread created and then deleted from its popover, followed by an edit of a block
elsewhere: the page keeps a `<span data-okf-comment-start="t_..." hidden>` marker of the deleted thread,
because the marker was not in the page's list of the elements the host knows. The page is not the page a
fresh Studio shows for the same text (content token 525 of the page differs).

A first case, a comment then an edit of a block elsewhere, is already equal on the old code: the patch
there leaves the stale records alone. It stays as a guard.

## The cause

`contentMorph` records, for every element it knows: its key (the host's key of the chunk or block), its
position (line signature) and, for a block, its source. After `applyThreadChange` renumbered the DOM, the
records stayed as they were: positions of the old lines, the markers added at the top level missing from
the elements it knows, the keys of blocks whose identifiers were renumbered. The fix is
`followThreadChange` in `src/page/modules/contentMorph.ts` (with `contentMorphThreadChange.ts`), called by
`applyThreadChange` after the DOM is renumbered: it renumbers the positions and the keys' sources, adds
the markers to the elements it knows, and drops the record of every block the comment touched.

The host had the same fault in another form: after the page answered, the host kept the render before the
comment and marked it outdated, so the next edit posted the whole content. The host record now follows the
comment too (`recordAfterThreadChange`), which is what makes the edit after a comment a delta of the same
size as an edit alone (`test/host/commentEditCost.test.ts`,
`evidence/r2-comment-edit-characters-red-on-old-code.txt`).
