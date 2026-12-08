# CR-583: before and after

Reproduce: `python -I <work>/render.py <docs folder> <out folder> <profile folder> <name>...`.

| Pair | Shows | Before | After |
|---|---|---|---|
| `cr-lifecycle` close note | the note no longer crosses the "your word" box | `overlap-cr-lifecycle-close-note.png` (a00ef33a) | `renders-bdb88ec/cr-lifecycle.png` (bdb88ec) |
| `surface-server` fetch and push | the box border no longer runs through the label | `overlap-surface-server-fetch-push.png` (a00ef33a) | `renders-bdb88ec/surface-server.png` (bdb88ec) |
| `cr-folder-lifecycle` | the one overflowing text of the base is gone | `before/cr-folder-lifecycle.png` (base 076a3dc) | `renders-bdb88ec/cr-folder-lifecycle.png` (bdb88ec) |

The other drawings have their after only, in `renders-bdb88ec/`: no before was asked for them.
`renders/` holds the earlier judgment's renders (a00ef33a).
