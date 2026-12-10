# CR-588 before and after

- Before: base build of `3701e616` (the `main` the branch starts from).
- After: head build of `622c5ebcb9c9d0ecc3005c85884e157b6c13d352`.
- Document: a made-up `demo.md` ("Rectangle helpers", one Python block), written by `../probe.py`.
- Reproduce: `<head>/.venv` Python, `python ../probe.py <head worktree> <base worktree> demo_flow`
  (and `colours` for the two light-code images), both worktrees compiled and bundled. The pages are
  the preview's own renderer, sanitizer, page script and stylesheets (the visual harness); the
  selection is a real mouse drag, and the file shown after Save is the one the product's comment
  controller wrote.
- "light" and "dark" are the preview theme. Code blocks keep their dark background in both (the
  default of `preview.codeBlocks.darkBackground`).

| Pair | Before | After | What it shows | Caption for the pull request |
| --- | --- | --- | --- | --- |
| Button, light | `before-comment-button-light.png` | `after-comment-button-light.png` | `width * height` selected in the code block | Selecting code: no Comment button before, a Comment button after (light) |
| Button, dark | `before-comment-button-dark.png` | `after-comment-button-dark.png` | the same | Selecting code, before and after (dark) |
| Highlight, light | `before-highlight-light.png` | `after-highlight-light.png` | the file that holds the passage comment: the base build lists it under Orphaned comments; the head underlines and tints the exact passage | The commented passage is highlighted in the code; an older version lists the thread as orphaned (light) |
| Highlight, dark | `before-highlight-dark.png` | `after-highlight-dark.png` | the same | The same (dark) |
| Popover, light | `before-popover-light.png` | `after-popover-light.png` | the popover, from the orphan entry before, from the highlight after | The thread opens from the highlighted code (light) |
| Popover, dark | `before-popover-dark.png` | `after-popover-dark.png` | the same | The same (dark) |
| Target not found, light | `before-target-not-found-light.png` | `after-target-not-found-light.png` | the passage was edited away: orphaned before; a badge on the code block and "Target not found" in the popover after | The passage is gone: badge on the block and "Target not found" (light) |
| Target not found, dark | `before-target-not-found-dark.png` | `after-target-not-found-dark.png` | the same | The same (dark) |

After only (no counterpart): `after-light-code-open.png` and `after-light-code-resolved.png`, the
highlight on a light code background (white preview theme, dark code background off), open
(amber underline, light tint) and resolved (dotted underline).

The older `v40-review-threads-on-code-light-900.png` and `v41-review-threads-on-code-dark-900.png`
in this folder were made at an earlier head and are not part of these pairs.
