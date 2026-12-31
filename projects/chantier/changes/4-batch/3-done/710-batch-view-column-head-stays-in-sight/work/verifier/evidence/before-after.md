# CR-710, before and after

Before: `4b79d1d` (base, origin/main when verified). After: `f484a69` (pushed head of PR 772).
Demo project `shop-api`, batch-03, light theme, `en-US`, board clock `2026-06-18T10:30:00Z`.

| Pair | Window | Shows |
| --- | --- | --- |
| `before-graph-phone.png`, `after-graph-phone.png` | 375x812, touch | Graph read about 450px from the top. Before: only the buttons are still in sight. After: title, figures, tabs, buttons and column head. |
| `before-dag-phone.png`, `after-dag-phone.png` | 375x812, touch | The same on DAG. |
| `before-graph-narrow.png`, `after-graph-narrow.png` | 900x700, mouse | The same on Graph in a narrow window. |
| `before-dag-narrow.png`, `after-dag-narrow.png` | 900x700, mouse | The same on DAG. |

## Reproduce

Scripts are in `../probes/`. `<W>` is the checkout at `f484a69`, `<B>` a detached worktree of `4b79d1d`,
`<a>` and `<o>` two empty throwaway folders under `work/scratch`.

1. `uv run --locked --project <W> python ../probes/setup.py <W> <a>`, then the same with `<B> <o>`.
2. In two background tasks: `python -I ../probes/board.py <W> <a>` and `python -I ../probes/board.py <B> <o>`.
3. `python ../probes/urls.py <head board URL> <base board URL>` (writes `urls.txt`, which holds the
   board keys: delete it afterwards).
4. `CHECKOUT=<W> uv run ../probes/cap.py`: for each pair it opens the tab, starts at the top of what
   scrolls (`.gunder` after, `.main` before), reads about 450px on (finger swipes on the phone, the
   wheel otherwise) and captures the window.
