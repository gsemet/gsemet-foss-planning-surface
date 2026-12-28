# Before and after

- Before: e7160890ed4b6ed36c81595befc79424f4b8c70f (the PR's base)
- After: c4cce63beb92dcf6adadef8c7b509594df62a7ca (the PR's head)

| Pair                                  | Before (e7160890)                      | After (c4cce63b)                                                                  |
| ------------------------------------- | -------------------------------------- | --------------------------------------------------------------------------------- |
| `dashboard-spending-pc.png`           | two tiles, then the ranking            | third tile: "at least 30 %", cut at batch 2, "3 of 4 batches"                      |
| `dashboard-spending-phone.png`        | two tiles, then the ranking            | the same tile, inside the 375 px width                                             |
| `dashboard-all-spending-pc.png`       | two tiles, then the ranking            | third tile pooled over the projects: "at least 30 %", "4 of 4 batches"             |
| `dashboard-all-spending-phone.png`    | two tiles, then the ranking            | the same tile, inside the 375 px width                                             |

Files are in `before/` and `after/`.

The demo holds no share: the closed records with shares are made up, added by `../shots.py` to the
temporary copy that `scripts/docs_screenshots.py` makes of the demo (`docs/demo/` unchanged). The
windows are taller than the script's (1400x1500, 375x2000) so the tile is in the picture.

Reproduce: `uv run --script ../shots.py <head checkout> <out>` for the after; add a detached checkout
of the base as a third argument for the before (its package is then the one served).
