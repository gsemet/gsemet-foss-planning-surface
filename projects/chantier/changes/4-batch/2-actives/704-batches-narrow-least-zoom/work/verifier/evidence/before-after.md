# CR-704: before and after

- Before: base `27bee4ccf92d50af5f7550b81d59b09606ae1270` (detached worktree).
- After: head `f14594cfe6aecef8c675a35982b26a1812d51fbc`.
- Real board in Chromium (Playwright), clock fixed at 2026-06-18T10:30:00Z, made-up paths, English.
- Every project name is made up: docs-portal, design-system-tokens (62/84 merged), shop-api,
  mobile-app, invoice-exporter-with-a-long-name, status-page.

## Pairs

Phone captures are at scale 2 (750px wide for a 375px window).

| Before | After | What it shows |
| --- | --- | --- |
| `before-phone-375x812.png` | `after-phone-375x812.png` | Opening on the phone. Before: one filling column, legend open. After: three whole columns, three-line heads, dots and a folded Legend, `-` off. |
| `before-phone-375x812-step124.png` | `after-phone-375x812.png` | The base at its own least step: heads of unequal height, a cut third column, cards under the head. |
| `before-w700x900.png` | `after-w700x900.png` | About 700px. Before: one column. After: five whole columns. |
| `before-phone-375x667.png` | `after-phone-375x667.png` | A short phone. After: both side columns are empty on opening (see `../../verify.md`, finding A). |
| `before-dense-375x812.png` | `after-dense-375x812.png` | Five projects with many CRs in progress (base set to step 124). After: no card under the head; the view rests at the top of the In progress band. |
| `before-w780x800-step180.png` | `after-w780x800-step180.png` | 780px window, step 180: the priority chip is out of view after. |
| (none) | `after-w780x800-step260.png` | Same window, step 260: the priority chip sits after the state icon. |
| (none) | `after-phone-375x812-legend.png` | The Legend unfolded by its button. |
| `before-wide1400.png` | `after-wide1400.png` | Unchanged: the wide Batches page. |
| `before-graphtab-phone.png` | `after-graphtab-phone.png` | Unchanged: a Batch page's Graph tab on the phone (pixel-identical). |

## Reproduce

The scripts are in `../probes/`. From that folder, for the base tree and then the head tree
(`p_evidence.py` names a capture `before-` only when the tree's folder is named `b`):

    uv run --script ver.py --checkout <tree> --surface main --probe p_evidence.py --out <dir>
    uv run --script ver.py --checkout <tree> --surface main --probe p_shots.py --out <dir>
    uv run --script ver.py --checkout <tree> --surface dense --probe p_shift.py --out <dir>/head   (or <dir>/base)
    uv run --script ver.py --checkout <tree> --surface main --probe p_chipshot.py --out <dir>

`ver.py` makes the made-up surface under the CR's `work/scratch/t` and removes it at the end.
