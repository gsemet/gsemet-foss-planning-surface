# Fix three editing gaps: rule button, sample insertion, dead branch

Three editing gaps found by the scenario walk of CR-709.

1. A click 10 px above a horizontal rule, at the left edge of the column, deletes the block above it.
   Owner's decision (2026-12-29): narrow the button, so it no longer reaches the neighbour block.
   (SwRS-MDOKFSTUDIO-EDIT-134)
2. A toolbar button that inserts a sample block, pressed with the caret in the middle of a paragraph,
   splits the paragraph. Owner's decision (2026-12-29): insert the sample after the paragraph. A
   selection still becomes the content of the block. (SwRS-MDOKFSTUDIO-EDIT-094 and its siblings)
3. An unreachable branch in `openFigureEditor`: remove it (decided by the Chief of Staff).
   (SwRS-MDOKFSTUDIO-EDIT-137)
