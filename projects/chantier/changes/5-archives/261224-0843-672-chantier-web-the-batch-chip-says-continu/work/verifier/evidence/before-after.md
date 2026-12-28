# CR-672: the Batch page's title row, before and after

Before: base `312e962`. After: pushed head `b7ccf2b`. Fictional demo, clock fixed, English, light theme.
The demo records no delivery, so `delivery` was added to
`docs/demo/projects/shop-api/changes/4-batch/batch.json` in the verifier's own detached worktree only.

| Pair | Before (`312e962`) | After (`b7ccf2b`) | What the chip shows |
| --- | --- | --- | --- |
| Continuous stack, laptop 1400x860 | `before-continuous-laptop.png` | `after-continuous-laptop.png` | `Stack · Foreman` -> `Continuous stack · Foreman` |
| Continuous stack, 375 px wide | `before-continuous-375.png` | `after-continuous-375.png` | the same; chip and legend pill on one row |
| Final stack, laptop 1400x860 | `before-final-laptop.png` | `after-final-laptop.png` | `Stack · Foreman` -> `Final stack · Foreman` |
| Final stack, 375 px wide | `before-final-375.png` | `after-final-375.png` | the same; chip and legend pill on one row |

The two "before" images of one size are byte-identical: the base ignores the delivery. One may stand for both.

The 375 px images are a 375x2000 mouse window, not the script's 375x812 touch phone. The script's phone
view opens the Batch page scrolled down to the work in progress, past the title row, at the base and at
the head. The only touch-pointer style rule (`css/views/batch-views.css`) sets how the view below
scrolls, not the title row.

## How to reproduce

From a checkout of chantier, with `<wt>` a detached worktree at the SHA and its demo's `batch.json`
holding `"delivery": "continuous-stack"` (or `"final"`) after `"mode": "stack"`:

- laptop: `just docs-screenshots-pr <out> <wt> batch` (keep `batch-pc.png`);
- 375 px: `uv run --script scripts/docs_screenshots.py --out <out> --checkout <wt> --views batch --widths 375 --height 2000` (`batch-w375.png`).

The files were then renamed to the names above.
