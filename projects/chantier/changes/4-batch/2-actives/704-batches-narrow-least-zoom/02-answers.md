# Answers

User, 2026-12-28: approved the proposal and its mock ("Oui, dans le batch"). Grilled enough.

On the Batches page at 760px of width or less (phone, sidebar), several projects:
1. It opens at the least zoom (the narrowest column step); a width the user chose stays kept.
2. Column widths fit the box so only whole columns show, no half column.
3. Heads: project name on one line with an ellipsis, merged count on one line, every head the same height.
4. The Finished and In progress bands line up across columns; cards are centred in their column.
5. Cards: the state icon is never clipped, the title has up to 3 lines with no mid-word hyphenation, no card hidden under the sticky head.
6. The legend is folded.
The causes of the defects were not checked in the code. Screenshot of today: screenshot-before.png.
The mock (approved): three columns on a phone, head of three short lines, cards with id and state icon on one line then the title, dots and "swipe for the other projects" below, "Legend" folded at the right.

Destination: running batch batch-38.
Spec critic: no, a visual change approved on a mock and proved by screenshots.

Spec-writer's open questions (settled by the Chief of Staff):
1. The mock is in `mock.html`. The project's coloured mark stays, small, before the name on the name's line. One dot per project.
2. Nearest whole number of columns, as specified: three on a 375px phone, four in a wider sidebar (the least zoom the user asked for).
3. "No card hidden under the head" is as specified: when the page places itself, not while the user scrolls.
