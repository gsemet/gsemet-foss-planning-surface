# CR-573 before and after

Page: a heading, a linked 1000 px image (orange, `[![diagram](diagram.png)](https://example.org/diagram)`),
a paragraph of a 300 px image (blue) then a 1000 px image (green), a closing sentence. Real renderer, real
page runtime and shipped stylesheet of each worktree, Chromium, 1200 px pane, Auto width, column 644 px.
Images are generated PNG files (striped, framed) beside the page. No username or home folder shows.

| Pair | Before: base `970f3d095e33c922781f6c21a3e189aa9eb41a96` | After: head `d2d83472c4986dba8cdc09ee5599a84687b5ee8e` |
| --- | --- | --- |
| Linked 1000 px image | `before-auto-base-970f3d09.png`: stays at the 644 px column, not marked wide | `after-auto-head-d2d83472.png`: marked wide, breakout 356 px, paragraph 1000 px |
| 300 px then 1000 px image | same file: paragraph 644 px, wide image squeezed to the column, narrow image alone on its line | same file: marked wide, breakout 356 px, paragraph 1000 px; each image at its own ratio, the narrow one left-aligned on its line |

Facts printed by the probe (`../capture-before-auto-base-970f3d09.log`, `../capture-after-auto-head-d2d83472.log`):

- before: `{"mode":"auto","column":644,"paragraphs":[{"first":"diagram","wide":false,"breakout":"","width":644},{"first":"narrow","wide":false,"breakout":"","width":644}]}`
- after: `{"mode":"auto","column":644,"paragraphs":[{"first":"diagram","wide":true,"breakout":"356px","width":1000},{"first":"narrow","wide":true,"breakout":"356px","width":1000}]}`

Reproduce (in a worktree with `out/` compiled by `npx tsc -p .`), from that worktree's root:
`node --import ./scripts/register-myst-patches.mjs <work>/verifier/capture.mjs <worktree root> <out png>`.

Seen in the after image: the page's floating toolbar (top right) overlaps the top right corner of the widened
linked image in the 1200 px pane; the toolbar is fixed to the window and does the same over a lone wide
image, so this is not the CR's.
