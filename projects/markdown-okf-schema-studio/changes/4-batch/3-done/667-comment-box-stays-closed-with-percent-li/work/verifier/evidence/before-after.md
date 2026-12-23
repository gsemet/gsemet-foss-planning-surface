# CR-667 before and after

Before: base `origin/main`, d2b79f1014a1f9cfdf7d549882d30e6706bdc74c. After: head 3d2c2b1fd022832e1f45c5dca36d2712f74e62cf.

| Pair | What it shows | Files |
| --- | --- | --- |
| Comment on the word `words`, page ending in `% a comment line` | before d2b79f1: the Comment button shows, a press opens no box; after 3d2c2b1: the box opens with the quote `words` | `before-comment-box.png`, `after-comment-box.png` |

Reproduce, from a tree at either SHA, after `npm run compile` and `npm run bundle`:
`node --import ./scripts/register-myst-patches.mjs ../shots.cjs . <out.png>` (`shots.cjs` is in `work/verifier/`).
The harness page has no VS Code theme, so the script sets opaque colours for the popups.

Text evidence: `flow-base.log` and `flow-head.log` (the same real gestures on both trees, with the box, the
ends posted, the clipboard, the grip release and the page errors). Both show `tests 0`: the probe is a plain script.
