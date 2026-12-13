# CR-608 before and after

Before: base `12fa1adb0bd9424d2f5bc058d7bcb083c5b9f07d`. After: head `a760cc0fe35b8107a7d421817a61c996d724b388`.

Same page for each pair: the real preview from the render pipeline in Playwright Chromium, 460 px pane,
2x scale, real scroll bars, the same dark numbered block, crop = the block plus 8 px.
"Light" is the white theme with the dark code background off.

| Before | After | Caption |
| --- | --- | --- |
| `base-dark-numbered-end.png` | `head-dark-numbered-end.png` | Dark numbered block scrolled to the end of its longest line: before, the last character touches the right border; after, it stops 1em before it. |
| `base-dark-numbered-start.png` | `head-dark-numbered-start.png` | The same block at scroll start: before, the lines are cut at the right border; after, they are clipped 1em before it. |
| `base-light-numbered-end.png` | `head-light-numbered-end.png` | Light numbered block scrolled to its end: before, no right margin; after, 1em. |
| `base-light-numbered-start.png` | `head-light-numbered-start.png` | Light numbered block at scroll start: before, cut at the border; after, clipped 1em before it. |

To reproduce (cwd = a compiled worktree of the commit, label `base` or `head`):

    node --import ./scripts/register-myst-patches.mjs <work/verifier/probe.js> <label> <work/verifier>
