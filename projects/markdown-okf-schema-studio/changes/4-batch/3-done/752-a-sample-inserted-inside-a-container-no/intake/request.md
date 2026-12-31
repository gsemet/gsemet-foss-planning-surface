# A sample inserted inside a container no longer splits it

# A sample block inserted inside a container splits it

Gap left by CR-746 (PR #901). With the caret inside a list item, quote, code, math or HTML block, definition list or pipe table, an inserted sample block is written at the caret and splits the block. One rarer shape: a heading directly after a list holding a <br> line. Expected: the sample goes after the whole block, as after a paragraph.
