# CR-698, before and after

Before: base 5f04c61. After: head 484a54b. Images in `evidence/`. Fictional demo board, clock fixed at
2026-06-18T10:30:00Z, Chromium, device scale 2 unless said. Taken by
`../scratch/verifier/shots.py <checkout> <out folder> <before|after>` (the technique of
`scripts/docs_screenshots.py`). Every image was opened: no user name, no home folder.

| Pair | Before (5f04c61) | After (484a54b) | What it shows |
|---|---|---|---|
| Project Graph, phone 375x812, page scrolled to its middle | evidence/graph-phone-scrolled-before.png | evidence/graph-phone-scrolled-after.png | Before, the line of buttons has scrolled away (its top at -150px). After, it stays under the page's bar. |
| Project Graph, computer window 900x700, page scrolled to its middle | evidence/graph-window-scrolled-before.png | evidence/graph-window-scrolled-after.png | The same, on a narrow computer window (line top -310px before, 50px after). |
| Batches page, phone 375x812, as it opens | evidence/batches-phone-open-before.png | evidence/batches-phone-open-after.png | One column fills the box on both; after, − and + are shown, + off. |
| Batches page, phone 375x812, after − | evidence/batches-phone-open-before.png (the base has no − button on a phone: nothing to press) | evidence/batches-phone-minus-after.png | Columns at 260px, the next project's column in sight. |
| Project Graph, phone, page at its top (scale 1) | evidence/graph-phone-top-before.png | evidence/graph-phone-top-after.png | The line is where it was before the change. |

After only (C4): evidence/menu-over-line-phone-after.png (the project menu drawn above the stuck line),
evidence/panel-over-line-window-after.png (the CR panel drawn above it, 900x700).
